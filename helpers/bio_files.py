import re

def parse_blast_file(input_path: str) -> list[str]:
   
    best_hits = []
    current_query_best_hit = None
    in_hits_section = False
    
    with open(input_path, 'r') as f:
        for line in f:
            stripped = line.strip()
   
            if stripped.startswith("Query="):
                if current_query_best_hit is not None:
                    best_hits.append(current_query_best_hit)
                current_query_best_hit = None
                in_hits_section = False
                
            elif stripped.startswith("Sequences producing significant alignments:"):
                in_hits_section = True
                continue
                
            if in_hits_section and stripped:
               
                if stripped.startswith("Score") or stripped.startswith("Max"):
                    continue
                    
                
                if current_query_best_hit is None:
                    desc = ""
                   
                    if '\t' in stripped:
                        cols = stripped.split('\t')
                        if len(cols) > 1:
                            desc = cols[1]
                    else:
                        
                        match = re.search(r'\s+\d+\s+[0-9.eE+-]+\s*$', stripped)
                        if match:
                           
                            text_part = stripped[:match.start()]
                            
                            parts = text_part.split(None, 1)
                            if len(parts) > 1:
                                desc = parts[1]
                        else:
                           
                            parts = stripped.split()
                            if len(parts) > 1:
                                desc = parts[1]
                    
                    if desc:
                        current_query_best_hit = desc
        
       
        if current_query_best_hit is not None:
            best_hits.append(current_query_best_hit)
            
    return sorted(best_hits)
