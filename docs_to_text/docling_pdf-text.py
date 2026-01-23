import os
from pathlib import Path
from docling.document_converter import DocumentConverter, PdfFormatOption
from docling.datamodel.pipeline_options import PdfPipelineOptions
from docling.datamodel.base_models import InputFormat

def convert_text_pdfs(input_folder, output_folder):
    in_path = Path(input_folder)
    out_path = Path(output_folder)
    out_path.mkdir(parents=True, exist_ok=True)
    
    pipeline_options = PdfPipelineOptions()
    pipeline_options.do_ocr = False
    pipeline_options.do_table_structure = True
    
    format_options = {
        InputFormat.PDF: PdfFormatOption(pipeline_options=pipeline_options)
    }

    print("Initializing Docling Model...")
    converter = DocumentConverter(format_options=format_options)
    pdf_files = list(in_path.glob("*.pdf"))
    
    if not pdf_files:
        print(f"No PDFs found in {input_folder}")
        return

    print(f"Processing {len(pdf_files)} files")
    
    for i, pdf_file in enumerate(pdf_files):
        try:
            print(f"[{i+1} of {len(pdf_files)}] {pdf_file.name} ", end=" ", flush=True)
            
            result = converter.convert(pdf_file)
            markdown_text = result.document.export_to_markdown()
            output_filename = f"{pdf_file.stem}.txt"
            with open(out_path / output_filename, "w", encoding="utf-8") as f:
                f.write(markdown_text)
            
        except Exception as e:
            print(f"\n Error {pdf_file.name}: {e}")

    print("\nBatch processing complete!")
    
INPUT_DIR = "text_based_PDFs"
OUTPUT_DIR = "converted_to_text"

if __name__ == "__main__":
    if not os.path.exists(INPUT_DIR):
        os.makedirs(INPUT_DIR)
        print(f"Created folder '{INPUT_DIR}'. Please put your PDFs there.")
    else:
        convert_text_pdfs(INPUT_DIR, OUTPUT_DIR)