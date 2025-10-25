from src.data_processor import load_and_merge_data
from src.map_visualizer import generate_facility_map
from src.report_generator import generate_pdf_report

def main():
    merged_gdf = load_and_merge_data()

    print("🔍 GAP SCORE DEBUG TABLE")
    print(merged_gdf[["name", "population", "buildings", "gap_score"]])

    generate_facility_map(merged_gdf, "output/facility_map.html")
    generate_pdf_report(merged_gdf, "output/report.pdf")

if __name__ == "__main__":
    main()
