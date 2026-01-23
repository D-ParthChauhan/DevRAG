import os
from pathlib import Path
from docling.document_converter import DocumentConverter

def batch_convert_img_to_txt(input_folder, output_folder):
        input_path = Path(input_folder)
        output_path = Path(output_folder)
        
        output_path.mkdir(parents=True, exist_ok=True)
        print("conveter step")
        converter= DocumentConverter()
        pdfs=list(input_path.glob("*.pdf"))
        
        print(f"Total {len(pdfs)} pdfs to be processed..")
        
        for i, pdf in enumerate(pdfs):
                print(f"Processing file { i+1 } of { len(pdfs)}")
                result =  converter.convert(pdf)
                out_text = result.document.export_to_markdown()
                
                out_name= pdf.stem+".txt"
                output_file_path = output_path / out_name
                with open(output_file_path, "w", encoding="utf-8") as f:
                        f.write(out_text)
                print("Done")
        print("Done!")

INPUT_DIR = "imgPDFs" 
OUTPUT_DIR = "converted_to_text"

if __name__ == "__main__":
    if not os.path.exists(INPUT_DIR):
        os.makedirs(INPUT_DIR)
        print(f"Created placeholder folder '{INPUT_DIR}'. Please put your PDFs there.")
    
    batch_convert_img_to_txt(INPUT_DIR, OUTPUT_DIR)