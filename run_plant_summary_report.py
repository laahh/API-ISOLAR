"""
Script untuk menjalankan Plant Summary Report Generator
"""
import sys
import argparse
from datetime import datetime
from plant_summary_report import PlantSummaryReportGenerator

def main():
    """Main function dengan command line arguments"""
    parser = argparse.ArgumentParser(description='Plant Summary Report Generator')
    parser.add_argument('--plant-id', type=int, help='Plant ID untuk generate report (optional)')
    parser.add_argument('--all-plants', action='store_true', help='Generate report untuk semua plants')
    parser.add_argument('--output', type=str, help='Nama file output Excel (optional)')
    
    args = parser.parse_args()
    
    print("🚀 Plant Summary Report Generator")
    print("=" * 50)
    
    # Initialize generator
    generator = PlantSummaryReportGenerator()
    
    if args.all_plants:
        # Generate report untuk semua plants
        print("📊 Generating report for all plants...")
        all_plants_data = generator.generate_all_plants_summary_report()
        
        if "error" not in all_plants_data:
            print(f"✅ All plants report generated successfully!")
            print(f"📈 Total plants: {all_plants_data.get('total_plants', 0)}")
            
            # Export to Excel
            print("📁 Exporting to Excel...")
            excel_file = generator.export_all_plants_to_excel(all_plants_data, args.output)
            if excel_file:
                print(f"✅ Excel file created: {excel_file}")
                
                # Show summary
                summaries = all_plants_data.get("all_plant_summaries", [])
                if summaries:
                    print("\n📋 Summary of all plants:")
                    for i, summary in enumerate(summaries, 1):
                        print(f"  {i}. {summary.get('Plant name', 'Unknown')} - {summary.get('Installed power(kWp)', 0)} kWp")
        else:
            print(f"❌ Error: {all_plants_data['error']}")
    
    else:
        # Generate report untuk plant tertentu
        plant_id = args.plant_id
        if plant_id:
            print(f"📊 Generating report for plant {plant_id}...")
        else:
            print("📊 Generating report for default plant...")
        
        report_data = generator.generate_plant_summary_report(plant_id)
        
        if "error" not in report_data:
            print("✅ Report generated successfully!")
            
            # Print summary data
            summary = report_data.get("plant_summary", {})
            print("\n📋 Plant Summary:")
            print("-" * 30)
            for key, value in summary.items():
                print(f"{key:25}: {value}")
            
            # Export to Excel
            print("\n📁 Exporting to Excel...")
            excel_file = generator.export_to_excel(report_data, args.output)
            if excel_file:
                print(f"✅ Excel file created: {excel_file}")
        else:
            print(f"❌ Error: {report_data['error']}")
    
    print("\n🎉 Process completed!")

if __name__ == "__main__":
    main()

