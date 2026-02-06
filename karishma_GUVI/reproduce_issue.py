import sys
import os

# Add backend to path
sys.path.append(os.path.abspath('backend'))

from llm.risk_scorer import RiskScorer
from nlp.extractors.clause_extractor import ClauseExtractor

# Sample high-risk contract text (Title Case)
sample_text = """
1. Termination
The Company may terminate this Agreement at any time without cause and without notice.
The Employee shall not terminate this Agreement.

2. Liability
The Consultant shall indemnify the Company against all claims without limitation.
The Company shall have no liability whatsoever.

3. Non-Compete
The Employee shall not compete with the Company for a period of 5 years after termination.

4. Jurisdiction
This Agreement is subject to the exclusive jurisdiction of the Courts of London.
"""

print(f"Analyzing text length: {len(sample_text)}")

# 1. Test Extraction
extractor = ClauseExtractor()
clauses = extractor.extract(sample_text)
print(f"Extracted {len(clauses)} clauses.")

# 2. Test Scoring
scorer = RiskScorer()
risk_analysis = scorer.score_contract("Employment Agreement", clauses)

# 3. Write Output
with open('debug_output.txt', 'w') as f:
    f.write(f"Analyzed text length: {len(sample_text)}\n")
    f.write(f"Extracted {len(clauses)} clauses.\n")
    for i, c in enumerate(clauses):
        f.write(f"Clause {i+1} Header: {c['header']}\n")
        f.write(f"Clause {i+1} Text snippets: {c['text'][:50]}...\n")
    
    f.write("\nRisk Analysis Result:\n")
    f.write(f"Score: {risk_analysis['composite_score']}\n")
    f.write(f"Level: {risk_analysis['risk_level']}\n")
    
    # Flags
    f.write("Flags:\n")
    for flag in risk_analysis['flags']:
        f.write(f"- {flag['type']}: {flag['description']}\n")
    
print("Debug output written to debug_output.txt")
