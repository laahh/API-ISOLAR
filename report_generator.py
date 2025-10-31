"""
Generator untuk report plant performance dengan filter harian, mingguan, dan bulanan
"""
import pandas as pd
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Any
from isolarcloud_api import ISolarCloudAPI
from config import ISolarCloudConfig
import json

class PlantReportGenerator:
    """Generator untuk report plant performance"""
    
    def __init__(self):
        self.api_client = ISolarCloudAPI()
        
    def generate_report(self, ps_id: int = None, filter_type: str = "daily", 
                       start_date: str = None, end_date: str = None) -> Dict:
        """
        Generate report berdasarkan filter yang dipilih
        
        Args:
            ps_id: Plant ID
            filter_type: "daily", "weekly", atau "monthly"
            start_date: Start date (format: YYYY-MM-DD)
            end_date: End date (format: YYYY-MM-DD)
            
        Returns:
            Report data dalam format dictionary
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
        
        # Get data based on filter type
        if filter_type == "daily":
            report_data = self._generate_daily_report(ps_id, plant_info, start_date, end_date)
        elif filter_type == "weekly":
            report_data = self._generate_weekly_report(ps_id, plant_info, start_date, end_date)
        elif filter_type == "monthly":
            report_data = self._generate_monthly_report(ps_id, plant_info, start_date, end_date)
        else:
            return {"error": "Invalid filter type. Use 'daily', 'weekly', or 'monthly'"}
        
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
    
    def _generate_daily_report(self, ps_id: int, plant_info: Dict, 
                              start_date: str, end_date: str) -> Dict:
        """Generate daily report"""
        print("📊 Generating daily report...")
        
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
            "summary": self._calculate_summary(report_rows)
        }
    
    def _generate_weekly_report(self, ps_id: int, plant_info: Dict, 
                              start_date: str, end_date: str) -> Dict:
        """Generate weekly report"""
        print("📊 Generating weekly report...")
        
        # Get devices for this plant
        devices_response = self.api_client.get_device_list(ps_id=ps_id)
        if devices_response.get("result_code") != "1":
            return {"error": "Failed to get devices"}
            
        devices = devices_response.get("result_data", {}).get("pageList", [])
        ps_key_list = [device.get("ps_key") for device in devices if device.get("ps_key")]
        
        if not ps_key_list:
            return {"error": "No devices found for plant"}
        
        # Get daily energy data for the period
        daily_energy_data = self.api_client.get_energy_data_daily(
            ps_id=ps_id,
            start_date=start_date.replace("-", ""),
            end_date=end_date.replace("-", "")
        )
        
        # Get realtime power data
        realtime_data = self.api_client.get_plant_realtime_data(ps_id=ps_id)
        
        # Process and aggregate data by week
        report_rows = []
        
        if daily_energy_data.get("result_code") == "1":
            energy_result = daily_energy_data.get("result_data", {})
            
            # Group data by week
            weekly_data = {}
            
            # Check if energy_result is a dictionary
            if isinstance(energy_result, dict):
                for ps_key, data_points in energy_result.items():
                    if isinstance(data_points, list):
                        device_info = next((d for d in devices if d.get("ps_key") == ps_key), {})
                        
                        for point in data_points:
                            if isinstance(point, dict):
                                timestamp = point.get("time_stamp", "")
                                week_key = self._get_week_key(timestamp)
                                
                                if week_key not in weekly_data:
                                    weekly_data[week_key] = {
                                        "daily_yield": 0,
                                        "total_yield": 0,
                                        "realtime_power": 0,
                                        "count": 0
                                    }
                                
                                weekly_data[week_key]["daily_yield"] += float(point.get("p1", 0))
                                weekly_data[week_key]["total_yield"] = float(point.get("p2", 0))  # Latest total
                                weekly_data[week_key]["realtime_power"] += self._get_realtime_power_for_timestamp(realtime_data, ps_key)
                                weekly_data[week_key]["count"] += 1
            else:
                print(f"⚠️  Energy result is not a dictionary: {type(energy_result)}")
                print(f"   Content: {energy_result}")
            
            # Create report rows
            for week_key, data in weekly_data.items():
                installed_power = float(plant_info.get("total_capcity", {}).get("value", 0))
                avg_realtime_power = data["realtime_power"] / data["count"] if data["count"] > 0 else 0
                weekly_equivalent_hours = data["daily_yield"] / installed_power if installed_power > 0 else 0
                
                report_row = {
                    "plant_name": plant_info.get("ps_name", ""),
                    "time": week_key,
                    "installed_power_kwp": installed_power,
                    "realtime_power_kw": avg_realtime_power,
                    "daily_yield_kwh": data["daily_yield"],
                    "total_yield_kwh": data["total_yield"],
                    "daily_equivalent_hours": weekly_equivalent_hours,
                    "daily_consumption_kwh": 0,
                    "total_power_consumption_kw": 0,
                    "daily_feed_in_kwh": 0,
                    "total_feed_in_kwh": 0,
                    "energy_purchased_today_kwh": 0,
                    "total_purchased_energy_kwh": 0,
                    "daily_load_consumption_kwh": 0
                }
                
                report_rows.append(report_row)
        else:
            print(f"⚠️  Daily energy data error: {daily_energy_data.get('result_msg', 'Unknown error')}")
        
        return {
            "filter_type": "weekly",
            "plant_info": plant_info,
            "date_range": {"start": start_date, "end": end_date},
            "report_data": report_rows,
            "summary": self._calculate_summary(report_rows)
        }
    
    def _generate_monthly_report(self, ps_id: int, plant_info: Dict, 
                                start_date: str, end_date: str) -> Dict:
        """Generate monthly report"""
        print("📊 Generating monthly report...")
        
        # Get devices for this plant
        devices_response = self.api_client.get_device_list(ps_id=ps_id)
        if devices_response.get("result_code") != "1":
            return {"error": "Failed to get devices"}
            
        devices = devices_response.get("result_data", {}).get("pageList", [])
        ps_key_list = [device.get("ps_key") for device in devices if device.get("ps_key")]
        
        if not ps_key_list:
            return {"error": "No devices found for plant"}
        
        # Get monthly energy data
        monthly_energy_data = self.api_client.get_energy_data_monthly(
            ps_id=ps_id,
            start_month=start_date[:7].replace("-", ""),  # YYYYMM
            end_month=end_date[:7].replace("-", "")
        )
        
        # Get realtime power data
        realtime_data = self.api_client.get_plant_realtime_data(ps_id=ps_id)
        
        # Process data
        report_rows = []
        
        if monthly_energy_data.get("result_code") == "1":
            energy_result = monthly_energy_data.get("result_data", {})
            
            # Check if energy_result is a dictionary
            if isinstance(energy_result, dict):
                for ps_key, data_points in energy_result.items():
                    if isinstance(data_points, list):
                        device_info = next((d for d in devices if d.get("ps_key") == ps_key), {})
                        
                        for point in data_points:
                            if isinstance(point, dict):
                                timestamp = point.get("time_stamp", "")
                                monthly_yield = float(point.get("p1", 0))  # Monthly yield
                                total_yield = float(point.get("p2", 0))  # Total yield
                                
                                # Get realtime power
                                realtime_power = self._get_realtime_power_for_timestamp(realtime_data, ps_key)
                                
                                # Calculate monthly equivalent hours
                                installed_power = float(plant_info.get("total_capcity", {}).get("value", 0))
                                monthly_equivalent_hours = monthly_yield / installed_power if installed_power > 0 else 0
                                
                                report_row = {
                                    "plant_name": plant_info.get("ps_name", ""),
                                    "time": self._format_timestamp(timestamp),
                                    "installed_power_kwp": installed_power,
                                    "realtime_power_kw": realtime_power,
                                    "daily_yield_kwh": monthly_yield,
                                    "total_yield_kwh": total_yield,
                                    "daily_equivalent_hours": monthly_equivalent_hours,
                                    "daily_consumption_kwh": 0,
                                    "total_power_consumption_kw": 0,
                                    "daily_feed_in_kwh": 0,
                                    "total_feed_in_kwh": 0,
                                    "energy_purchased_today_kwh": 0,
                                    "total_purchased_energy_kwh": 0,
                                    "daily_load_consumption_kwh": 0
                                }
                                
                                report_rows.append(report_row)
            else:
                print(f"⚠️  Energy result is not a dictionary: {type(energy_result)}")
                print(f"   Content: {energy_result}")
        else:
            print(f"⚠️  Monthly energy data error: {monthly_energy_data.get('result_msg', 'Unknown error')}")
        
        return {
            "filter_type": "monthly",
            "plant_info": plant_info,
            "date_range": {"start": start_date, "end": end_date},
            "report_data": report_rows,
            "summary": self._calculate_summary(report_rows)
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
    
    def _get_week_key(self, timestamp: str) -> str:
        """Get week key from timestamp"""
        try:
            dt = datetime.strptime(timestamp, "%Y%m%d%H%M%S")
            # Get start of week (Monday)
            start_of_week = dt - timedelta(days=dt.weekday())
            return start_of_week.strftime("%Y-%m-%d")
        except:
            return timestamp[:8]  # Fallback to YYYYMMDD
    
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
            filename = f"plant_performance_{filter_type}_report_{timestamp}.xlsx"
        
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
        
        print(f"✅ Report exported to: {filename}")
        return filename
