from orchestration.atlas_graph import (
    atlas_graph
)

query = input(
    "What do you want Atlas to research?\n\n"
)

result = atlas_graph.invoke(

    {
        "query": query,
        "human_revision_count":0,
        "max_human_revision":3,
        "evaluation_revision_count":0,
        "max_evaluation_revisions":2
    }

)

print("\n")
print("=" * 50)
print("RESEARCH")
print("=" * 50)

print(
    result["research"]
)

print("\n")
print("=" * 50)
print("INSIGHTS")
print("=" * 50)

print(
    result["insights"]
)

print("\n")
print("=" * 50)
print("REFLECTIONS")
print("=" * 50)

print(
    result["reflection"]
)
print("\n")
print("=" * 50)
print("RECOMMENDATIONS")
print("=" * 50)
print(result["recommendations"])

report = result["report"]

print("\nEXECUTIVE SUMMARY\n")
print(report.executive_summary)

print("\nKEY FINDINGS\n")

for item in report.key_findings:
    print("-", item)

print("\nTHINGS TO LEARN\n")

for item in report.things_to_learn:
    print("-", item)

print("\nPROJECTS TO BUILD\n")

for item in report.projects_to_build:
    print("-", item)

print("\nCONFIDENCE SCORE")
print(report.confidence_score)

print("\nFINAL VERDICT")
print(report.final_verdict)