import re
import json
import os

# CONFIGURATION
SOURCE_FILES = [
    r"C:\Users\thakk\Desktop\ANTIGRAVITY_RECOVERED\and 1000 suggessions.md",
    r"C:\Users\thakk\Desktop\ANTIGRAVITY_RECOVERED\and 1000 suggessions-instructions.md"
]
TARGET_FILE = r"C:\Users\thakk\Desktop\pi_custom_directives\00_Cortex\01_Laws\Antigravity_Genome.json"

# HARDWARE CONSTRAINTS (MSI GF63)
VRAM_LIMIT = "4GB"
RESTRICTED_KEYWORDS = ["render", "enscape", "v-ray", "3d", "revit", "train", "model", "navisworks", "clash"]

def parse_files(files):
    genome = []
    seen_ids = set()
    
    # Regex to find: "1. **`Name`**: Description" or "1. **Name**: Description"
    # Matches: Number, Name (inside ** and optionally `), Description
    pattern = re.compile(r"(\d+)\.\s+\*\*(?:`?)(.*?)(?:`?)\*\*:\s+(.*)")
    
    # Regex for Pillar headers: "### 🧠 Pillar I: Name"
    pillar_pattern = re.compile(r"###\s+.*Pillar\s+[IVX]+:\s+(.*)")
    
    current_pillar = "General"

    for file_path in files:
        if not os.path.exists(file_path):
            print(f"Skipping missing file: {file_path}")
            continue
            
        with open(file_path, "r", encoding="utf-8") as f:
            lines = f.readlines()
            
        for line in lines:
            line = line.strip()
            
            # Update Pillar
            pillar_match = pillar_pattern.search(line)
            if pillar_match:
                current_pillar = pillar_match.group(1).strip()
                continue
                
            # Extract Item
            match = pattern.search(line)
            if match:
                item_id = int(match.group(1))
                name = match.group(2).strip()
                logic = match.group(3).strip()
                
                if item_id in seen_ids:
                    continue
                seen_ids.add(item_id)
                
                # Hardware Check
                constraint = "None"
                is_restricted = False
                for kw in RESTRICTED_KEYWORDS:
                    if kw in logic.lower() or kw in name.lower():
                        constraint = f"Hardware-Limit-Check: MSI GF63 ({VRAM_LIMIT} VRAM)"
                        is_restricted = True
                        break
                
                # Tags
                tags = ["#Antigravity", f"#{current_pillar.split()[0]}"]
                if is_restricted:
                    tags.append("#Restricted")
                    tags.append("#HardwareAware")
                
                item = {
                    "id": item_id,
                    "pillar": current_pillar,
                    "logic": logic,
                    "name": name, # Added for readability, though strict schema asked for 'logic'
                    "tags": tags,
                    "constraint": constraint
                }
                genome.append(item)

    return genome

def save_genome(genome, path):
    # Ensure dir exists
    os.makedirs(os.path.dirname(path), exist_ok=True)
    
    with open(path, "w", encoding="utf-8") as f:
        json.dump(genome, f, indent=2)
    print(f"Successfully minted {len(genome)} items to the Antigravity Genome.")

if __name__ == "__main__":
    print("Starting Antigravity Ingestion...")
    genome_data = parse_files(SOURCE_FILES)
    save_genome(genome_data, TARGET_FILE)
