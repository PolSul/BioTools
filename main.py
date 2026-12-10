from helpers.bio_files import parse_blast_file

def convert_multiline_fasta_to_oneline(input_fasta: str, output_fasta: str = None) -> None:
    
    if output_fasta is None:
       
        if '.' in input_fasta:
            base, ext = input_fasta.rsplit('.', 1)
            output_fasta = f"{base}_oneline.{ext}"
        else:
            output_fasta = f"{input_fasta}_oneline"
        
    with open(input_fasta, 'r') as fin, open(output_fasta, 'w') as fout:
        current_header = None
        current_seq_parts = []
        
        for line in fin:
            line = line.strip()
            if not line:
                continue
                
            if line.startswith('>'):
                
                if current_header is not None:
                    fout.write(f"{current_header}\n{''.join(current_seq_parts)}\n")
                
                current_header = line
                current_seq_parts = []
            else:
                current_seq_parts.append(line)
        
      
        if current_header is not None:
            fout.write(f"{current_header}\n{''.join(current_seq_parts)}\n")

def parse_blast_output(input_file: str, output_file: str) -> None:
    
    best_hits = parse_blast_file(input_file)
    
    with open(output_file, 'w') as f:
        for hit in best_hits:
            f.write(f"{hit}\n")
            
    print(f"BLAST results parsed and saved to: {output_file}")

if __name__ == "__main__":
    # Примеры вызова функций:
    
    # 1. Конвертация FASTA
    # convert_multiline_fasta_to_oneline("example_data/multiline.fasta")
    
    # 2. Парсинг BLAST
    # parse_blast_output("example_data/example_blast_results.txt", "best_hits.txt")
    pass
            
    print(f"FASTA converted successfully: {output_fasta}")
