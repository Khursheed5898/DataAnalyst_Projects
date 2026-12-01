import os
import sys

# Add root directory to python path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from backend.analytics_engine import fetch_logs_dataframe, generate_analytics_summary, export_excel_pivot_report
from scripts.seed_logs import populate_sample_logs
from backend.database import queries_collection

def main():
    print("=" * 70)
    print("   AVID AI: Recruiter & Visitor Query Analytics Pipeline (Python/Pandas)")
    print("=" * 70)
    
    # Check if database has logs, otherwise seed automatically
    count = queries_collection.count_documents({})
    if count == 0:
        print("\n[Notice] No existing query logs found in database. Auto-seeding 50 realistic events...")
        populate_sample_logs(50)
        
    df = fetch_logs_dataframe()
    summary = generate_analytics_summary()
    
    print("\n[1] DATASET OVERVIEW (Loaded via MongoDB & Pandas):")
    print(f"  • Total Logged Inquiries : {summary['total_queries']}")
    print(f"  • Unique Visitor Sessions : {summary['total_sessions']}")
    print(f"  • Recruiter Traffic Ratio : {summary['recruiter_percentage']}%")
    print(f"  • Avg Response Latency    : {summary['avg_latency_ms']} ms")
    print(f"  • Avg Response Relevance  : {summary['avg_relevance_score']}%")
    
    print("\n[2] PIVOT TABLE: QUESTION CATEGORIES BREAKDOWN:")
    cat_df = df["category"].value_counts().reset_index()
    cat_df.columns = ["Category", "Count"]
    cat_df["Share %"] = ((cat_df["Count"] / len(df)) * 100).round(1)
    print(cat_df.to_string(index=False))
    
    print("\n[3] PIVOT TABLE: HIGH-INTEREST PROJECT TOPICS (Recruiter Focus):")
    proj_filter = df[df["project_topic"] != "General / Portfolio"]
    if not proj_filter.empty:
        proj_df = proj_filter["project_topic"].value_counts().reset_index()
        proj_df.columns = ["Project Topic", "Mentions"]
        proj_df["Share %"] = ((proj_df["Mentions"] / len(proj_filter)) * 100).round(1)
        print(proj_df.to_string(index=False))
    else:
        print("  No specific project mentions recorded yet.")
        
    print("\n[4] VISITOR PERSONA SEGMENTATION:")
    vis_df = df["visitor_type"].value_counts().reset_index()
    vis_df.columns = ["Persona", "Count"]
    vis_df["Share %"] = ((vis_df["Count"] / len(df)) * 100).round(1)
    print(vis_df.to_string(index=False))
    
    print("\n[5] GENERATING MULTI-TAB EXCEL PIVOT TABLES WORKBOOK...")
    reports_dir = os.path.join(os.path.dirname(__file__), "..", "reports")
    os.makedirs(reports_dir, exist_ok=True)
    report_path = os.path.join(reports_dir, "recruiter_analytics_report.xlsx")
    
    excel_stream = export_excel_pivot_report()
    with open(report_path, "wb") as f:
        f.write(excel_stream.getvalue())
        
    print(f"  [SUCCESS] Excel Pivot Report saved at:")
    print(f"            {os.path.abspath(report_path)}")
    print(f"  Sheets included:")
    print("    - Executive_Summary (KPIs, strategic recommendations to boost response relevance)")
    print("    - Category_Pivot (Aggregated counts, latency, and relevance scores)")
    print("    - Project_Interest_Pivot (Cross-tabulation of project mentions vs visitor personas)")
    print("    - Raw_Interaction_Logs (Full MongoDB event data with formatted columns)")
    print("=" * 70)

if __name__ == "__main__":
    main()
