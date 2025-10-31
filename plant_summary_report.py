"""
Plant Summary Report Generator
Membuat report summary plant dengan format tabel seperti yang ditampilkan dalam gambar
"""
import pandas as pd
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Any
from isolarcloud_api import ISolarCloudAPI
from config import ISolarCloudConfig
import json

class PlantSummaryReportGenerator:
    """Generator untuk Plant Summary Report"""
    
    def __init__(self):
        self.api_client = ISolarCloudAPI()
        
    def generate_plant_summary_report(self, ps_id: int = None) -> Dict:
        """
        Generate plant summary report dengan format tabel seperti gambar
        
        Args:
            ps_id: Plant/Station ID (optional, default dari config)
            
        Returns:
            Dictionary berisi data report summary plant
        """
        if ps_id is None:
            ps_id = ISolarCloudConfig.PS_ID
            
        print(f"🔄 Generating plant summary report for plant {ps_id}...")
        
        # Get plant info
        plant_info = self._get_plant_info(ps_id)
        if not plant_info:
            return {"error": "Plant not found"}
        
        # Get device info untuk inverter S/N
        device_info = self._get_device_info(ps_id)
        
        # Get realtime data untuk yield today
        realtime_data = self.api_client.get_plant_realtime_data(ps_id=ps_id)
        
        # Get energy data untuk yield today dan total yield
        energy_data = self.api_client.get_energy_data_daily(ps_id=ps_id)
        
        # Calculate equivalent hours
        equivalent_hours = self._calculate_equivalent_hours(plant_info, realtime_data)
        
        # Format data sesuai dengan tabel dalam gambar
        summary_data = self._format_summary_data(
            plant_info, device_info, realtime_data, energy_data, equivalent_hours
        )
        
        return {
            "plant_summary": summary_data,
            "plant_info": plant_info,
            "device_info": device_info,
            "realtime_data": realtime_data,
            "energy_data": energy_data,
            "generated_at": datetime.now().isoformat(),
            "ps_id": ps_id
        }
    
    def _get_plant_info(self, ps_id: int) -> Optional[Dict]:
        """Get plant information"""
        plants_response = self.api_client.get_plant_list()
        
        if plants_response.get("result_code") != "1":
            return None
            
        plants = plants_response.get("result_data", {}).get("pageList", [])
        
        for plant in plants:
            if plant.get("ps_id") == ps_id:
                return plant
                
        return None
    
    def _get_device_info(self, ps_id: int) -> Optional[Dict]:
        """Get device information untuk inverter S/N"""
        devices_response = self.api_client.get_device_list(ps_id=ps_id)
        
        if devices_response.get("result_code") != "1":
            return None
            
        devices = devices_response.get("result_data", {}).get("pageList", [])
        
        # Ambil device pertama (biasanya inverter)
        if devices:
            return devices[0]
            
        return None
    
    def _calculate_equivalent_hours(self, plant_info: Dict, realtime_data: Dict) -> float:
        """Calculate equivalent hours"""
        try:
            # Get installed power
            installed_power_value = plant_info.get("total_capcity", {}).get("value", "0")
            installed_power = float(installed_power_value) if installed_power_value != "--" else 0
            
            # Get today's yield dari realtime data atau plant info
            today_energy_value = plant_info.get("today_energy", {}).get("value", "0")
            today_energy = float(today_energy_value) if today_energy_value != "--" else 0
            
            # Convert dari MWh ke kWh jika perlu
            if plant_info.get("today_energy", {}).get("unit") == "MWh":
                today_energy = today_energy * 1000
            
            # Calculate equivalent hours
            if installed_power > 0:
                equivalent_hours = today_energy / installed_power
                return round(equivalent_hours, 2)
            else:
                return 0.0
                
        except (ValueError, TypeError, ZeroDivisionError):
            return 0.0
    
    def _format_summary_data(self, plant_info: Dict, device_info: Dict, 
                           realtime_data: Dict, energy_data: Dict, equivalent_hours: float) -> Dict:
        """Format data sesuai dengan tabel dalam gambar"""
        
        # Extract data dari plant_info
        plant_name = plant_info.get("ps_name", "")
        
        # Installed power
        installed_power_value = plant_info.get("total_capcity", {}).get("value", "0")
        installed_power = float(installed_power_value) if installed_power_value != "--" else 0
        
        # Grid connection date
        grid_connection_date = plant_info.get("install_date", "")
        if grid_connection_date:
            try:
                # Format tanggal dari "2025-07-16 15:00:14" ke "2025-07-16"
                grid_connection_date = grid_connection_date.split(" ")[0]
            except:
                pass
        
        # Yield today
        yield_today_value = plant_info.get("today_energy", {}).get("value", "0")
        yield_today = float(yield_today_value) if yield_today_value != "--" else 0
        
        # Convert dari MWh ke kWh jika perlu
        if plant_info.get("today_energy", {}).get("unit") == "MWh":
            yield_today = yield_today * 1000
        
        # Total yield
        total_yield_value = plant_info.get("total_energy", {}).get("value", "0")
        total_yield = float(total_yield_value) if total_yield_value != "--" else 0
        
        # Convert dari MWh ke kWh jika perlu
        if plant_info.get("total_energy", {}).get("unit") == "MWh":
            total_yield = total_yield * 1000
        
        # Revenue today
        revenue_today_value = plant_info.get("today_income", {}).get("value", "0")
        revenue_today = float(revenue_today_value) if revenue_today_value != "--" else 0
        
        # Total CO2 reduction
        co2_reduction_value = plant_info.get("co2_reduce", {}).get("value", "0")
        co2_reduction = float(co2_reduction_value) if co2_reduction_value != "--" else 0
        
        # Plant address
        plant_address = plant_info.get("ps_location", "")
        
        # Inverter S/N
        inverter_sn = ""
        if device_info:
            inverter_sn = device_info.get("device_sn", "")
        
        # Format data sesuai tabel
        summary_data = {
            "Plant name": plant_name,
            "Installed power(kWp)": installed_power,
            "Grid connection date": grid_connection_date,
            "Yield today (kWh)": yield_today,
            "Total yield(kWh)": total_yield,
            "Equivalent hours(h)": equivalent_hours,
            "Revenue today": f"{revenue_today:,.2f}(IDR)",
            "Total CO2 reduction(kg)": co2_reduction,
            "Plant address": plant_address,
            "Inverter S/N": inverter_sn
        }
        
        return summary_data
    
    def export_to_excel(self, report_data: Dict, filename: str = None) -> str:
        """Export plant summary report to Excel file"""
        if "error" in report_data:
            print(f"❌ Error: {report_data['error']}")
            return None
        
        if not filename:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            ps_id = report_data.get("ps_id", "unknown")
            filename = f"plant_summary_report_{ps_id}_{timestamp}.xlsx"
        
        # Create DataFrame dari summary data
        summary_data = report_data.get("plant_summary", {})
        df = pd.DataFrame([summary_data])
        
        if df.empty:
            print("❌ No data to export")
            return None
        
        # Export to Excel dengan formatting
        with pd.ExcelWriter(filename, engine='openpyxl') as writer:
            # Main summary sheet
            df.to_excel(writer, sheet_name='Plant Summary', index=False)
            
            # Additional info sheet
            plant_info = report_data.get("plant_info", {})
            if plant_info:
                plant_df = pd.DataFrame([plant_info])
                plant_df.to_excel(writer, sheet_name='Plant Info', index=False)
            
            # Device info sheet
            device_info = report_data.get("device_info", {})
            if device_info:
                device_df = pd.DataFrame([device_info])
                device_df.to_excel(writer, sheet_name='Device Info', index=False)
            
            # Data source info
            data_source_info = {
                "Generated At": report_data.get("generated_at", ""),
                "Plant ID": report_data.get("ps_id", ""),
                "Plant Name": summary_data.get("Plant name", ""),
                "Report Type": "Plant Summary Report"
            }
            data_source_df = pd.DataFrame([data_source_info])
            data_source_df.to_excel(writer, sheet_name='Data Source', index=False)
            
            # Format worksheet
            self._format_excel_worksheet(writer.sheets['Plant Summary'])
        
        print(f"✅ Plant summary report exported to: {filename}")
        return filename
    
    def _format_excel_worksheet(self, worksheet):
        """Format Excel worksheet untuk tampilan yang lebih baik"""
        from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
        
        # Header formatting
        header_font = Font(bold=True, color="FFFFFF")
        header_fill = PatternFill(start_color="4472C4", end_color="4472C4", fill_type="solid")
        header_alignment = Alignment(horizontal="center", vertical="center")
        
        # Data formatting
        data_alignment = Alignment(horizontal="left", vertical="center")
        
        # Border
        thin_border = Border(
            left=Side(style='thin'),
            right=Side(style='thin'),
            top=Side(style='thin'),
            bottom=Side(style='thin')
        )
        
        # Apply formatting to header row
        for cell in worksheet[1]:
            cell.font = header_font
            cell.fill = header_fill
            cell.alignment = header_alignment
            cell.border = thin_border
        
        # Apply formatting to data rows
        for row in worksheet.iter_rows(min_row=2):
            for cell in row:
                cell.alignment = data_alignment
                cell.border = thin_border
        
        # Auto-adjust column widths
        for column in worksheet.columns:
            max_length = 0
            column_letter = column[0].column_letter
            for cell in column:
                try:
                    if len(str(cell.value)) > max_length:
                        max_length = len(str(cell.value))
                except:
                    pass
            adjusted_width = min(max_length + 2, 50)
            worksheet.column_dimensions[column_letter].width = adjusted_width
    
    def generate_all_plants_summary_report(self) -> Dict:
        """Generate summary report untuk semua plants"""
        print("🔄 Generating summary report for all plants...")
        
        # Get all plants
        plants_response = self.api_client.get_plant_list()
        
        if plants_response.get("result_code") != "1":
            return {"error": "Failed to get plants list"}
        
        plants = plants_response.get("result_data", {}).get("pageList", [])
        
        all_summaries = []
        
        for plant in plants:
            ps_id = plant.get("ps_id")
            if ps_id:
                print(f"Processing plant {ps_id}: {plant.get('ps_name', 'Unknown')}")
                
                # Generate summary untuk plant ini
                plant_summary = self.generate_plant_summary_report(ps_id)
                
                if "error" not in plant_summary:
                    all_summaries.append(plant_summary.get("plant_summary", {}))
        
        return {
            "all_plant_summaries": all_summaries,
            "total_plants": len(all_summaries),
            "generated_at": datetime.now().isoformat()
        }
    
    def export_all_plants_to_excel(self, all_summaries_data: Dict, filename: str = None) -> str:
        """Export semua plant summaries ke Excel"""
        if "error" in all_summaries_data:
            print(f"❌ Error: {all_summaries_data['error']}")
            return None
        
        if not filename:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"all_plants_summary_report_{timestamp}.xlsx"
        
        # Create DataFrame dari semua summaries
        summaries = all_summaries_data.get("all_plant_summaries", [])
        df = pd.DataFrame(summaries)
        
        if df.empty:
            print("❌ No data to export")
            return None
        
        # Export to Excel
        with pd.ExcelWriter(filename, engine='openpyxl') as writer:
            # Main summary sheet
            df.to_excel(writer, sheet_name='All Plants Summary', index=False)
            
            # Summary statistics
            summary_stats = {
                "Total Plants": all_summaries_data.get("total_plants", 0),
                "Generated At": all_summaries_data.get("generated_at", ""),
                "Report Type": "All Plants Summary Report"
            }
            stats_df = pd.DataFrame([summary_stats])
            stats_df.to_excel(writer, sheet_name='Summary Statistics', index=False)
            
            # Format worksheet
            self._format_excel_worksheet(writer.sheets['All Plants Summary'])
        
        print(f"✅ All plants summary report exported to: {filename}")
        return filename

def main():
    """Main function untuk testing"""
    print("🚀 Starting Plant Summary Report Generator...")
    
    # Initialize generator
    generator = PlantSummaryReportGenerator()
    
    # Generate report untuk plant default
    print("\n📊 Generating report for default plant...")
    report_data = generator.generate_plant_summary_report()
    
    if "error" not in report_data:
        print("✅ Report generated successfully!")
        
        # Print summary data
        summary = report_data.get("plant_summary", {})
        print("\n📋 Plant Summary:")
        for key, value in summary.items():
            print(f"  {key}: {value}")
        
        # Export to Excel
        print("\n📁 Exporting to Excel...")
        excel_file = generator.export_to_excel(report_data)
        if excel_file:
            print(f"✅ Excel file created: {excel_file}")
    else:
        print(f"❌ Error: {report_data['error']}")
    
    # Generate report untuk semua plants
    print("\n📊 Generating report for all plants...")
    all_plants_data = generator.generate_all_plants_summary_report()
    
    if "error" not in all_plants_data:
        print(f"✅ All plants report generated successfully! Total: {all_plants_data.get('total_plants', 0)} plants")
        
        # Export all plants to Excel
        print("\n📁 Exporting all plants to Excel...")
        excel_file = generator.export_all_plants_to_excel(all_plants_data)
        if excel_file:
            print(f"✅ Excel file created: {excel_file}")
    else:
        print(f"❌ Error: {all_plants_data['error']}")

if __name__ == "__main__":
    main()

