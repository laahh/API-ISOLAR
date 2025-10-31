"""
Demo script untuk Plant Summary Report Generator
Menunjukkan berbagai cara penggunaan fitur report summary plant
"""
from plant_summary_report import PlantSummaryReportGenerator
from datetime import datetime
import json

def demo_single_plant_report():
    """Demo untuk generate report single plant"""
    print("🔍 Demo: Single Plant Report")
    print("=" * 40)
    
    generator = PlantSummaryReportGenerator()
    
    # Generate report untuk plant default
    print("Generating report for default plant...")
    report_data = generator.generate_plant_summary_report()
    
    if "error" not in report_data:
        print("✅ Report generated successfully!")
        
        # Show summary data
        summary = report_data.get("plant_summary", {})
        print("\n📋 Plant Summary:")
        for key, value in summary.items():
            print(f"  {key:25}: {value}")
        
        # Export to Excel
        print("\n📁 Exporting to Excel...")
        excel_file = generator.export_to_excel(report_data)
        if excel_file:
            print(f"✅ Excel file created: {excel_file}")
    else:
        print(f"❌ Error: {report_data['error']}")
    
    print("\n" + "=" * 40)

def demo_all_plants_report():
    """Demo untuk generate report semua plants"""
    print("🔍 Demo: All Plants Report")
    print("=" * 40)
    
    generator = PlantSummaryReportGenerator()
    
    # Generate report untuk semua plants
    print("Generating report for all plants...")
    all_plants_data = generator.generate_all_plants_summary_report()
    
    if "error" not in all_plants_data:
        print(f"✅ All plants report generated successfully!")
        print(f"📈 Total plants: {all_plants_data.get('total_plants', 0)}")
        
        # Show summary of all plants
        summaries = all_plants_data.get("all_plant_summaries", [])
        if summaries:
            print("\n📋 Summary of all plants:")
            for i, summary in enumerate(summaries, 1):
                print(f"  {i}. {summary.get('Plant name', 'Unknown')} - {summary.get('Installed power(kWp)', 0)} kWp")
        
        # Export to Excel
        print("\n📁 Exporting to Excel...")
        excel_file = generator.export_all_plants_to_excel(all_plants_data)
        if excel_file:
            print(f"✅ Excel file created: {excel_file}")
    else:
        print(f"❌ Error: {all_plants_data['error']}")
    
    print("\n" + "=" * 40)

def demo_specific_plant_report():
    """Demo untuk generate report plant tertentu"""
    print("🔍 Demo: Specific Plant Report")
    print("=" * 40)
    
    generator = PlantSummaryReportGenerator()
    
    # List of plant IDs to test
    plant_ids = [1628944, 1628837, 1628814, 1628806, 1616916]
    
    for ps_id in plant_ids:
        print(f"\nGenerating report for plant {ps_id}...")
        report_data = generator.generate_plant_summary_report(ps_id)
        
        if "error" not in report_data:
            summary = report_data.get("plant_summary", {})
            print(f"✅ {summary.get('Plant name', 'Unknown')} - {summary.get('Installed power(kWp)', 0)} kWp")
        else:
            print(f"❌ Error: {report_data['error']}")
    
    print("\n" + "=" * 40)

def demo_custom_filename():
    """Demo untuk generate report dengan nama file custom"""
    print("🔍 Demo: Custom Filename")
    print("=" * 40)
    
    generator = PlantSummaryReportGenerator()
    
    # Generate report dengan nama file custom
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    custom_filename = f"custom_plant_report_{timestamp}.xlsx"
    
    print(f"Generating report with custom filename: {custom_filename}")
    report_data = generator.generate_plant_summary_report()
    
    if "error" not in report_data:
        print("✅ Report generated successfully!")
        
        # Export dengan nama file custom
        excel_file = generator.export_to_excel(report_data, custom_filename)
        if excel_file:
            print(f"✅ Excel file created: {excel_file}")
    else:
        print(f"❌ Error: {report_data['error']}")
    
    print("\n" + "=" * 40)

def demo_data_analysis():
    """Demo untuk analisis data dari report"""
    print("🔍 Demo: Data Analysis")
    print("=" * 40)
    
    generator = PlantSummaryReportGenerator()
    
    # Generate report untuk semua plants
    all_plants_data = generator.generate_all_plants_summary_report()
    
    if "error" not in all_plants_data:
        summaries = all_plants_data.get("all_plant_summaries", [])
        
        if summaries:
            print("📊 Data Analysis:")
            
            # Calculate totals
            total_capacity = sum(summary.get("Installed power(kWp)", 0) for summary in summaries)
            total_yield_today = sum(summary.get("Yield today (kWh)", 0) for summary in summaries)
            total_revenue_today = sum(float(summary.get("Revenue today", "0").replace(",", "").replace("(IDR)", "")) for summary in summaries)
            total_co2_reduction = sum(summary.get("Total CO2 reduction(kg)", 0) for summary in summaries)
            
            print(f"  Total Capacity: {total_capacity:,.2f} kWp")
            print(f"  Total Yield Today: {total_yield_today:,.2f} kWh")
            print(f"  Total Revenue Today: {total_revenue_today:,.2f} IDR")
            print(f"  Total CO2 Reduction: {total_co2_reduction:,.2f} kg")
            
            # Find best performing plant
            best_yield_plant = max(summaries, key=lambda x: x.get("Yield today (kWh)", 0))
            print(f"\n🏆 Best Performing Plant Today:")
            print(f"  {best_yield_plant.get('Plant name', 'Unknown')} - {best_yield_plant.get('Yield today (kWh)', 0)} kWh")
            
            # Find largest plant
            largest_plant = max(summaries, key=lambda x: x.get("Installed power(kWp)", 0))
            print(f"\n🏭 Largest Plant:")
            print(f"  {largest_plant.get('Plant name', 'Unknown')} - {largest_plant.get('Installed power(kWp)', 0)} kWp")
    else:
        print(f"❌ Error: {all_plants_data['error']}")
    
    print("\n" + "=" * 40)

def main():
    """Main demo function"""
    print("🚀 Plant Summary Report Generator - Demo")
    print("=" * 50)
    print(f"Demo started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print()
    
    try:
        # Run all demos
        demo_single_plant_report()
        demo_all_plants_report()
        demo_specific_plant_report()
        demo_custom_filename()
        demo_data_analysis()
        
        print("🎉 All demos completed successfully!")
        
    except Exception as e:
        print(f"❌ Demo failed with error: {str(e)}")
        import traceback
        traceback.print_exc()
    
    print(f"\nDemo completed at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

if __name__ == "__main__":
    main()

