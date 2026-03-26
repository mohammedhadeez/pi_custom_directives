import timeit

RESTRICTED_KEYWORDS = ["render", "enscape", "v-ray", "3d", "revit", "train", "model", "navisworks", "clash"]
VRAM_LIMIT = "4GB"

logic = "A script that runs every hour, reads the Evolution_Log.txt, and updates root.md without human intervention."
name = "Auto-Reflector.ps1"

def current_logic():
    constraint = "None"
    is_restricted = False
    for kw in RESTRICTED_KEYWORDS:
        if kw in logic.lower() or kw in name.lower():
            constraint = f"Hardware-Limit-Check: MSI GF63 ({VRAM_LIMIT} VRAM)"
            is_restricted = True
            break

def optimized_logic():
    constraint = "None"
    is_restricted = False
    logic_lower = logic.lower()
    name_lower = name.lower()
    for kw in RESTRICTED_KEYWORDS:
        if kw in logic_lower or kw in name_lower:
            constraint = f"Hardware-Limit-Check: MSI GF63 ({VRAM_LIMIT} VRAM)"
            is_restricted = True
            break

if __name__ == "__main__":
    iterations = 1000000
    current_time = timeit.timeit(current_logic, number=iterations)
    optimized_time = timeit.timeit(optimized_logic, number=iterations)

    print(f"Iterations: {iterations}")
    print(f"Current logic time: {current_time:.4f} seconds")
    print(f"Optimized logic time: {optimized_time:.4f} seconds")
    print(f"Improvement: {(current_time - optimized_time) / current_time * 100:.2f}%")
