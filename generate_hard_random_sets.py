import random
import os
import argparse

def generate_masked_unsat(n_traps, n_backbone, filename):  
    clauses = []
    
    # 1. Variables
    trap_start = 1
    backbone_start = n_traps + 1
    
    traps = list(range(trap_start, trap_start + n_traps))
    backbone = list(range(backbone_start, backbone_start + n_backbone))
    
    # 2. Generate Random 3-SAT Core (Ratio 4.3 for Hardness/UNSAT)
    m_clauses = int(4.3 * n_traps)
    
    for _ in range(m_clauses):
        # Random 3-clause from Traps
        c = random.sample(traps, 3)
        lits = [x if random.random() > 0.5 else -x for x in c]
        
        # 3. Add Backbone Mask
        b_var = random.choice(backbone)
        
        lits.append(b_var)
        
        clauses.append(lits)
        
    
    real_backbone_size = len(clauses) 

    # Re-generate backbone based on clause count
    backbone = list(range(backbone_start, backbone_start + len(clauses)))
    
    final_clauses = []
    for i, c in enumerate(clauses):
        b = backbone[i]
        c[-1] = b 
        final_clauses.append(c)
        
    n_vars_total = backbone[-1]
    
    with open(filename, 'w') as f:
        f.write(f"p cnf {n_vars_total} {len(final_clauses)}\n")
        for c in final_clauses:
            f.write(" ".join(map(str, c)) + " 0\n")

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", default="datasets/adversarial", help="Output directory")
    parser.add_argument("--count", type=int, default=10, help="Number of instances")
    parser.add_argument("--hard", action="store_true", help="Generate extra hard instances")
    args = parser.parse_args()
    
    if not os.path.exists(args.out):
        os.makedirs(args.out)
        
    print(f"Generating {args.count} adversarial instances in {args.out}...")
    
    for i in range(args.count):
        if args.hard:
            n_traps = 500  # Harder Random Core
        else:
            n_traps = 200  # Standard Hard Core
            
        fname = os.path.join(args.out, f"adv_mask_n{n_traps}_{i}.cnf")
        generate_masked_unsat(n_traps, 100, fname)
        
    print("Done.")

if __name__ == "__main__":
    main()
