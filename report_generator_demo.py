"""
Demo version dengan data sample untuk testing Plant Performance Report Generator
"""
import pandas as pd
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Any
from isolarcloud_api import ISolarCloudAPI
from config import ISolarCloudConfig
import json

class PlantReportGeneratorDemo:
    """Demo version dengan data sample untuk testing"""
    
    def __init__(self):
        self.api_client = ISolarCloudAPI()
        self.use_sample_data = True  # Flag untuk menggunakan data sample
        
    def generate_report(self, ps_id: int = None, filter_type: str = "daily", 
                       start_date: str = None, end_date: str = None) -> Dict:
        """
        Generate report dengan data sample untuk testing
        """
        if ps_id is None:
            ps_id = ISolarCloudConfig.PS_ID
            
        print(f"🔄 Generating {filter_type} report for plant {ps_id}...")
        
        # Get plant info
        plant_info = self._get_plant_info(ps_id)
        if not plant_info:
            return {"error": "Plant not found"}
        
        # Set default dates if not provided
        if not start_date or not end_date:
            start_date, end_date = self._get_default_dates(filter_type)
        
        # Generate sample data
        if self.use_sample_data:
            report_data = self._generate_sample_report(ps_id, plant_info, filter_type, start_date, end_date)
        else:
            # Use real API data
            if filter_type == "daily":
                report_data = self._generate_daily_report_real(ps_id, plant_info, start_date, end_date)
            elif filter_type == "weekly":
                report_data = self._generate_weekly_report_real(ps_id, plant_info, start_date, end_date)
            elif filter_type == "monthly":
                report_data = self._generate_monthly_report_real(ps_id, plant_info, start_date, end_date)
            else:
                return {"error": "Invalid filter type"}
        
        return report_data
    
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
    
    def _get_default_dates(self, filter_type: str) -> tuple:
        """Get default start and end dates based on filter type"""
        now = datetime.now()
        
        if filter_type == "daily":
            # Last 7 days
            start_date = (now - timedelta(days=7)).strftime("%Y-%m-%d")
            end_date = now.strftime("%Y-%m-%d")
        elif filter_type == "weekly":
            # Last 4 weeks
            start_date = (now - timedelta(weeks=4)).strftime("%Y-%m-%d")
            end_date = now.strftime("%Y-%m-%d")
        elif filter_type == "monthly":
            # Last 12 months
            start_date = (now - timedelta(days=365)).strftime("%Y-%m-%d")
            end_date = now.strftime("%Y-%m-%d")
        else:
            start_date = end_date = now.strftime("%Y-%m-%d")
            
        return start_date, end_date
    
    def _generate_sample_report(self, ps_id: int, plant_info: Dict, 
                               filter_type: str, start_date: str, end_date: str) -> Dict:
        """Generate report dengan data sample"""
        print(f"📊 Generating {filter_type} sample report...")
        
        # Parse dates
        start_dt = datetime.strptime(start_date, "%Y-%m-%d")
        end_dt = datetime.strptime(end_date, "%Y-%m-%d")
        
        # Generate sample data based on filter type
        report_rows = []
        
        if filter_type == "daily":
            # Generate daily data
            current_date = start_dt
            while current_date <= end_dt:
                # Simulate daily data
                daily_yield = 500 + (current_date.day % 7) * 100  # Vary by day
                total_yield = 30000 + daily_yield  # Cumulative
                realtime_power = 50 + (current_date.day % 5) * 20  # Vary by day
                
                installed_power = float(plant_info.get("total_capcity", {}).get("value", 158.76))
                daily_equivalent_hours = daily_yield / installed_power if installed_power > 0 else 0
                
                report_row = {
                    "plant_name": plant_info.get("ps_name", ""),
                    "time": current_date.strftime("%Y-%m-%d"),
                    "installed_power_kwp": installed_power,
                    "realtime_power_kw": realtime_power,
                    "daily_yield_kwh": daily_yield,
                    "total_yield_kwh": total_yield,
                    "daily_equivalent_hours": daily_equivalent_hours,
                    "daily_consumption_kwh": daily_yield * 0.8,  # 80% consumption
                    "total_power_consumption_kw": realtime_power * 0.9,
                    "daily_feed_in_kwh": daily_yield * 0.2,  # 20% feed-in
                    "total_feed_in_kwh": total_yield * 0.2,
                    "energy_purchased_today_kwh": daily_yield * 0.1,  # 10% purchased
                    "total_purchased_energy_kwh": total_yield * 0.1,
                    "daily_load_consumption_kwh": daily_yield * 0.7  # 70% load consumption
                }
                
                report_rows.append(report_row)
                current_date += timedelta(days=1)
        
        elif filter_type == "weekly":
            # Generate weekly data
            current_date = start_dt
            week_count = 0
            
            while current_date <= end_dt:
                # Get start of week (Monday)
                week_start = current_date - timedelta(days=current_date.weekday())
                week_end = week_start + timedelta(days=6)
                
                if week_end > end_dt:
                    week_end = end_dt
                
                # Simulate weekly aggregated data
                weekly_yield = 3000 + week_count * 200  # Increase over weeks
                total_yield = 30000 + weekly_yield
                avg_realtime_power = 60 + week_count * 5
                
                installed_power = float(plant_info.get("total_capcity", {}).get("value", 158.76))
                weekly_equivalent_hours = weekly_yield / installed_power if installed_power > 0 else 0
                
                report_row = {
                    "plant_name": plant_info.get("ps_name", ""),
                    "time": f"Week {week_count + 1} ({week_start.strftime('%Y-%m-%d')} to {week_end.strftime('%Y-%m-%d')})",
                    "installed_power_kwp": installed_power,
                    "realtime_power_kw": avg_realtime_power,
                    "daily_yield_kwh": weekly_yield,
                    "total_yield_kwh": total_yield,
                    "daily_equivalent_hours": weekly_equivalent_hours,
                    "daily_consumption_kwh": weekly_yield * 0.8,
                    "total_power_consumption_kw": avg_realtime_power * 0.9,
                    "daily_feed_in_kwh": weekly_yield * 0.2,
                    "total_feed_in_kwh": total_yield * 0.2,
                    "energy_purchased_today_kwh": weekly_yield * 0.1,
                    "total_purchased_energy_kwh": total_yield * 0.1,
                    "daily_load_consumption_kwh": weekly_yield * 0.7
                }
                
                report_rows.append(report_row)
                current_date = week_end + timedelta(days=1)
                week_count += 1
        
        elif filter_type == "monthly":
            # Generate monthly data
            current_date = start_dt.replace(day=1)  # Start of month
            
            while current_date <= end_dt:
                # Get end of month
                if current_date.month == 12:
                    next_month = current_date.replace(year=current_date.year + 1, month=1)
                else:
                    next_month = current_date.replace(month=current_date.month + 1)
                
                month_end = next_month - timedelta(days=1)
                
                if month_end > end_dt:
                    month_end = end_dt
                
                # Simulate monthly data
                monthly_yield = 15000 + current_date.month * 1000  # Vary by month
                total_yield = 30000 + monthly_yield
                avg_realtime_power = 70 + current_date.month * 2
                
                installed_power = float(plant_info.get("total_capcity", {}).get("value", 158.76))
                monthly_equivalent_hours = monthly_yield / installed_power if installed_power > 0 else 0
                
                report_row = {
                    "plant_name": plant_info.get("ps_name", ""),
                    "time": current_date.strftime("%Y-%m"),
                    "installed_power_kwp": installed_power,
                    "realtime_power_kw": avg_realtime_power,
                    "daily_yield_kwh": monthly_yield,
                    "total_yield_kwh": total_yield,
                    "daily_equivalent_hours": monthly_equivalent_hours,
                    "daily_consumption_kwh": monthly_yield * 0.8,
                    "total_power_consumption_kw": avg_realtime_power * 0.9,
                    "daily_feed_in_kwh": monthly_yield * 0.2,
                    "total_feed_in_kwh": total_yield * 0.2,
                    "energy_purchased_today_kwh": monthly_yield * 0.1,
                    "total_purchased_energy_kwh": total_yield * 0.1,
                    "daily_load_consumption_kwh": monthly_yield * 0.7
                }
                
                report_rows.append(report_row)
                current_date = next_month
        
        return {
            "filter_type": filter_type,
            "plant_info": plant_info,
            "date_range": {"start": start_date, "end": end_date},
            "report_data": report_rows,
            "summary": self._calculate_summary(report_rows),
            "is_sample_data": True
        }
    
    def _generate_daily_report_real(self, ps_id: int, plant_info: Dict, 
                                   start_date: str, end_date: str) -> Dict:
        """Generate daily report dengan data real dari API"""
        print("📊 Generating daily report dengan data real...")
        
        # Get devices for this plant
        devices_response = self.api_client.get_device_list(ps_id=ps_id)
        if devices_response.get("result_code") != "1":
            return {"error": "Failed to get devices"}
            
        devices = devices_response.get("result_data", {}).get("pageList", [])
        ps_key_list = [device.get("ps_key") for device in devices if device.get("ps_key")]
        
        if not ps_key_list:
            return {"error": "No devices found for plant"}
        
        # Get daily energy data
        daily_energy_data = self.api_client.get_energy_data_daily(
            ps_id=ps_id,
            start_date=start_date.replace("-", ""),
            end_date=end_date.replace("-", "")
        )
        
        print(f"🔍 Debug daily energy data: {json.dumps(daily_energy_data, indent=2)[:500]}...")
        
        # Get realtime power data
        realtime_data = self.api_client.get_plant_realtime_data(ps_id=ps_id)
        
        # Process data
        report_rows = []
        
        # Parse daily energy data
        if daily_energy_data.get("result_code") == "1":
            energy_result = daily_energy_data.get("result_data", {})
            
            # Check if energy_result is a dictionary
            if isinstance(energy_result, dict):
                for ps_key, data_points in energy_result.items():
                    if isinstance(data_points, list):
                        device_info = next((d for d in devices if d.get("ps_key") == ps_key), {})
                        
                        for point in data_points:
                            if isinstance(point, dict):
                                timestamp = point.get("time_stamp", "")
                                daily_yield = float(point.get("p1", 0))  # Daily yield
                                total_yield = float(point.get("p2", 0))  # Total yield
                                
                                # Get realtime power for this timestamp
                                realtime_power = self._get_realtime_power_for_timestamp(realtime_data, ps_key)
                                
                                # Calculate daily equivalent hours
                                installed_power = float(plant_info.get("total_capcity", {}).get("value", 0))
                                daily_equivalent_hours = daily_yield / installed_power if installed_power > 0 else 0
                                
                                report_row = {
                                    "plant_name": plant_info.get("ps_name", ""),
                                    "time": self._format_timestamp(timestamp),
                                    "installed_power_kwp": installed_power,
                                    "realtime_power_kw": realtime_power,
                                    "daily_yield_kwh": daily_yield,
                                    "total_yield_kwh": total_yield,
                                    "daily_equivalent_hours": daily_equivalent_hours,
                                    "daily_consumption_kwh": 0,  # Not available in API
                                    "total_power_consumption_kw": 0,  # Not available in API
                                    "daily_feed_in_kwh": 0,  # Not available in API
                                    "total_feed_in_kwh": 0,  # Not available in API
                                    "energy_purchased_today_kwh": 0,  # Not available in API
                                    "total_purchased_energy_kwh": 0,  # Not available in API
                                    "daily_load_consumption_kwh": 0  # Not available in API
                                }
                                
                                report_rows.append(report_row)
            else:
                print(f"⚠️  Energy result is not a dictionary: {type(energy_result)}")
                print(f"   Content: {energy_result}")
        else:
            print(f"⚠️  Daily energy data error: {daily_energy_data.get('result_msg', 'Unknown error')}")
        
        return {
            "filter_type": "daily",
            "plant_info": plant_info,
            "date_range": {"start": start_date, "end": end_date},
            "report_data": report_rows,
            "summary": self._calculate_summary(report_rows),
            "is_sample_data": False
        }
    
    def _generate_weekly_report_real(self, ps_id: int, plant_info: Dict, 
                                   start_date: str, end_date: str) -> Dict:
        """Generate weekly report dengan data real dari API"""
        print("📊 Generating weekly report dengan data real...")
        
        # Similar implementation to daily but with weekly aggregation
        # For now, return empty data to avoid complexity
        return {
            "filter_type": "weekly",
            "plant_info": plant_info,
            "date_range": {"start": start_date, "end": end_date},
            "report_data": [],
            "summary": {},
            "is_sample_data": False
        }
    
    def _generate_monthly_report_real(self, ps_id: int, plant_info: Dict, 
                                    start_date: str, end_date: str) -> Dict:
        """Generate monthly report dengan data real dari API"""
        print("📊 Generating monthly report dengan data real...")
        
        # Similar implementation to daily but with monthly aggregation
        # For now, return empty data to avoid complexity
        return {
            "filter_type": "monthly",
            "plant_info": plant_info,
            "date_range": {"start": start_date, "end": end_date},
            "report_data": [],
            "summary": {},
            "is_sample_data": False
        }
    
    def _get_realtime_power_for_timestamp(self, realtime_data: Dict, ps_key: str) -> float:
        """Get realtime power for specific ps_key"""
        if realtime_data.get("result_code") != "1":
            return 0.0
            
        device_points = realtime_data.get("result_data", {}).get("device_point_list", [])
        
        for point in device_points:
            if point.get("ps_key") == ps_key:
                # Look for active power (83022)
                for measurement in point.get("point_list", []):
                    if measurement.get("point_id") == "83022":
                        return float(measurement.get("value", 0))
        
        return 0.0
    
    def _format_timestamp(self, timestamp: str) -> str:
        """Format timestamp to readable format"""
        try:
            if len(timestamp) == 14:  # YYYYMMDDHHMMSS
                dt = datetime.strptime(timestamp, "%Y%m%d%H%M%S")
                return dt.strftime("%Y-%m-%d %H:%M")
            elif len(timestamp) == 8:  # YYYYMMDD
                dt = datetime.strptime(timestamp, "%Y%m%d")
                return dt.strftime("%Y-%m-%d")
            else:
                return timestamp
        except:
            return timestamp
    
    def _calculate_summary(self, report_rows: List[Dict]) -> Dict:
        """Calculate summary statistics"""
        if not report_rows:
            return {}
        
        total_daily_yield = sum(row.get("daily_yield_kwh", 0) for row in report_rows)
        total_total_yield = max(row.get("total_yield_kwh", 0) for row in report_rows)
        avg_realtime_power = sum(row.get("realtime_power_kw", 0) for row in report_rows) / len(report_rows)
        avg_equivalent_hours = sum(row.get("daily_equivalent_hours", 0) for row in report_rows) / len(report_rows)
        
        return {
            "total_daily_yield_kwh": total_daily_yield,
            "total_total_yield_kwh": total_total_yield,
            "average_realtime_power_kw": avg_realtime_power,
            "average_equivalent_hours": avg_equivalent_hours,
            "data_points": len(report_rows)
        }
    
    def export_to_excel(self, report_data: Dict, filename: str = None) -> str:
        """Export report to Excel file"""
        if "error" in report_data:
            print(f"❌ Error: {report_data['error']}")
            return None
        
        if not filename:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filter_type = report_data.get("filter_type", "report")
            is_sample = report_data.get("is_sample_data", False)
            sample_suffix = "_sample" if is_sample else ""
            filename = f"plant_performance_{filter_type}_report{sample_suffix}_{timestamp}.xlsx"
        
        # Create DataFrame
        df = pd.DataFrame(report_data.get("report_data", []))
        
        if df.empty:
            print("❌ No data to export")
            return None
        
        # Rename columns to match the report format
        column_mapping = {
            "plant_name": "Plant name",
            "time": "Time",
            "installed_power_kwp": "Installed power(kWp)",
            "realtime_power_kw": "Real-time power(kW)",
            "daily_yield_kwh": "Daily yield(kWh)",
            "total_yield_kwh": "Total yield(kWh)",
            "daily_equivalent_hours": "Daily equivalent hours(h)",
            "daily_consumption_kwh": "Daily consumption(kWh)",
            "total_power_consumption_kw": "Total power consumption(kW)",
            "daily_feed_in_kwh": "Daily feed-in(kWh)",
            "total_feed_in_kwh": "Total feed-in(kWh)",
            "energy_purchased_today_kwh": "Energy purchased today(kWh)",
            "total_purchased_energy_kwh": "Total purchased energy(kWh)",
            "daily_load_consumption_kwh": "Daily load consumption(kWh)"
        }
        
        df = df.rename(columns=column_mapping)
        
        # Export to Excel
        with pd.ExcelWriter(filename, engine='openpyxl') as writer:
            # Main report sheet
            df.to_excel(writer, sheet_name='Plant Performance', index=False)
            
            # Summary sheet
            summary_data = report_data.get("summary", {})
            if summary_data:
                summary_df = pd.DataFrame([summary_data])
                summary_df.to_excel(writer, sheet_name='Summary', index=False)
            
            # Plant info sheet
            plant_info = report_data.get("plant_info", {})
            if plant_info:
                plant_df = pd.DataFrame([plant_info])
                plant_df.to_excel(writer, sheet_name='Plant Info', index=False)
            
            # Data source info
            data_source_info = {
                "Data Source": "Sample Data" if report_data.get("is_sample_data", False) else "Real API Data",
                "Generated At": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "Filter Type": report_data.get("filter_type", "N/A"),
                "Date Range": f"{report_data.get('date_range', {}).get('start', 'N/A')} to {report_data.get('date_range', {}).get('end', 'N/A')}"
            }
            data_source_df = pd.DataFrame([data_source_info])
            data_source_df.to_excel(writer, sheet_name='Data Source', index=False)
        
        print(f"✅ Report exported to: {filename}")
        return filename
