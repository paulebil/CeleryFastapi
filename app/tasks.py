import os
import subprocess
from .celery_app import celery_app

@celery_app.task(name="app.tasks.convert_to_pdf_task")
def convert_to_pdf_task(file_path: str, filename: str) -> str:
    """
    Convert a Word document to PDF using unoconv (LibreOffice).
    """
    output_dir = "/converted_files"
    pdf_filename = os.path.splitext(filename)[0] + ".pdf"
    pdf_path = os.path.join(output_dir, pdf_filename)

    try:
        # Run unoconv to convert file
        subprocess.run(
            [
                "libreoffice",
                "--headless",
                "--convert-to", "pdf",
                "--outdir", output_dir,
                file_path,
            ],
            check=True,
        )
        return pdf_path
    except subprocess.CalledProcessError as e:
        raise RuntimeError(f"Failed to convert {filename}: {str(e)}")
