"""
Module untuk export data ke Excel
"""
import pandas as pd
from typing import List, Dict, Any
from datetime import datetime
import os

class ExcelExporter:
    """Class untuk export data ke Excel"""
    
    def __init__(self, output_file: str = "isolarcloud_data.xlsx"):
        self.output_file = output_file
        
    def export_devices_data(self, devices_data: List[Dict]) -> str:
        """
        Export data device ke Excel dengan multiple sheets
        
        Args:
            devices_data: List data device
            
        Returns:
            Path file Excel yang dibuat
        """
        if not devices_data:
            print("Tidak ada data untuk di-export")
            return None
        
        # Buat timestamp untuk nama file
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"isolarcloud_data_{timestamp}.xlsx"
        
        with pd.ExcelWriter(filename, engine='openpyxl') as writer:
            # Sheet 1: Summary semua device
            self._create_device_summary_sheet(writer, devices_data)
            
            # Sheet 2: Data realtime
            self._create_device_realtime_sheet(writer, devices_data)
            
            # Sheet 3: Data energi
            self._create_device_energy_sheet(writer, devices_data)
            
            # Sheet 4: Data alarm
            self._create_device_alarm_sheet(writer, devices_data)
            
            # Sheet 5: Data detail per device
            self._create_device_detail_sheet(writer, devices_data)
        
        print(f"Data berhasil di-export ke: {filename}")
        return filename
    
    def export_plants_monitoring_data(self, plants_data: List[Dict]) -> str:
        """
        Export data monitoring plant ke Excel dengan multiple sheets
        
        Args:
            plants_data: List data monitoring plant
            
        Returns:
            Path file Excel yang dibuat
        """
        if not plants_data:
            print("Tidak ada data untuk di-export")
            return None
        
        # Buat timestamp untuk nama file
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"isolarcloud_monitoring_data_{timestamp}.xlsx"
        
        with pd.ExcelWriter(filename, engine='openpyxl') as writer:
            # Sheet 1: Summary semua plant
            self._create_plant_summary_sheet(writer, plants_data)
            
            # Sheet 2: Data monitoring
            self._create_plant_monitoring_sheet(writer, plants_data)
            
            # Sheet 3: Data realtime
            self._create_plant_realtime_sheet(writer, plants_data)
            
            # Sheet 4: Data energi
            self._create_plant_energy_sheet(writer, plants_data)
            
            # Sheet 5: Data pendapatan
            self._create_plant_income_sheet(writer, plants_data)
            
            # Sheet 6: Data device per plant
            self._create_plant_devices_sheet(writer, plants_data)
            
            # Sheet 7: Data detail per plant
            self._create_plant_detail_sheet(writer, plants_data)
        
        print(f"Data monitoring berhasil di-export ke: {filename}")
        return filename
    
    def export_comprehensive_report(self, comprehensive_data: Dict) -> str:
        """
        Export data report komprehensif ke Excel
        
        Args:
            comprehensive_data: Data report komprehensif
            
        Returns:
            Path file Excel yang dibuat
        """
        # Buat timestamp untuk nama file
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"isolarcloud_comprehensive_report_{timestamp}.xlsx"
        
        with pd.ExcelWriter(filename, engine='openpyxl') as writer:
            # Sheet 1: Executive Summary
            self._create_executive_summary_sheet(writer, comprehensive_data)
            
            # Sheet 2: Plant Performance
            self._create_plant_performance_sheet(writer, comprehensive_data)
            
            # Sheet 3: Device Performance
            self._create_device_performance_sheet(writer, comprehensive_data)
            
            # Sheet 4: Realtime Data
            self._create_realtime_data_sheet(writer, comprehensive_data)
            
            # Sheet 5: Daily Energy
            self._create_daily_energy_sheet(writer, comprehensive_data)
            
            # Sheet 6: Monthly Energy
            self._create_monthly_energy_sheet(writer, comprehensive_data)
            
            # Sheet 7: Yearly Energy
            self._create_yearly_energy_sheet(writer, comprehensive_data)
            
            # Sheet 8: Minute Power Data
            self._create_minute_power_sheet(writer, comprehensive_data)
            
            # Sheet 9: Raw Data
            self._create_raw_data_sheet(writer, comprehensive_data)
        
        print(f"Report komprehensif berhasil di-export ke: {filename}")
        return filename
    
    def export_historical_minute_data(self, historical_data: Dict) -> str:
        """
        Export data historis per menit ke Excel
        
        Args:
            historical_data: Data historis per menit
            
        Returns:
            Path file Excel yang dibuat
        """
        # Buat timestamp untuk nama file
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"isolarcloud_historical_minute_data_{timestamp}.xlsx"
        
        with pd.ExcelWriter(filename, engine='openpyxl') as writer:
            # Sheet 1: Summary
            self._create_historical_summary_sheet(writer, historical_data)
            
            # Sheet 2: Raw Data
            self._create_historical_raw_sheet(writer, historical_data)
            
            # Sheet 3: Power Data
            self._create_historical_power_sheet(writer, historical_data)
            
            # Sheet 4: Voltage Data
            self._create_historical_voltage_sheet(writer, historical_data)
            
            # Sheet 5: Current Data
            self._create_historical_current_sheet(writer, historical_data)
            
            # Sheet 6: Temperature Data
            self._create_historical_temperature_sheet(writer, historical_data)
            
            # Sheet 7: Energy Data
            self._create_historical_energy_sheet(writer, historical_data)
            
            # Sheet 8: MPPT Data
            self._create_historical_mppt_sheet(writer, historical_data)
            
            # Sheet 9: String Data
            self._create_historical_string_sheet(writer, historical_data)
        
        print(f"Data historis per menit berhasil di-export ke: {filename}")
        return filename
    
    def _create_historical_summary_sheet(self, writer: pd.ExcelWriter, data: Dict):
        """Buat sheet summary data historis"""
        summary_data = []
        
        if data.get("result_code") == "1":
            summary_info = data.get("summary", {})
            converted_data = data.get("converted_data", {})
            
            # Overall summary
            summary_row = {
                "Metric": "Total Devices",
                "Value": summary_info.get("total_devices", 0),
                "Unit": "Count"
            }
            summary_data.append(summary_row)
            
            summary_row = {
                "Metric": "Total Data Points",
                "Value": summary_info.get("total_data_points", 0),
                "Unit": "Count"
            }
            summary_data.append(summary_row)
            
            summary_row = {
                "Metric": "Time Range Start",
                "Value": summary_info.get("time_range", {}).get("start", ""),
                "Unit": "Timestamp"
            }
            summary_data.append(summary_row)
            
            summary_row = {
                "Metric": "Time Range End",
                "Value": summary_info.get("time_range", {}).get("end", ""),
                "Unit": "Timestamp"
            }
            summary_data.append(summary_row)
            
            # Device summaries
            for ps_key, device_data in converted_data.items():
                device_info = device_data.get("device_info", {})
                device_summary = device_data.get("summary", {})
                
                summary_row = {
                    "Metric": f"Device {device_info.get('device_name', ps_key)}",
                    "Value": device_summary.get("total_points", 0),
                    "Unit": "Data Points"
                }
                summary_data.append(summary_row)
        
        if summary_data:
            df_summary = pd.DataFrame(summary_data)
            df_summary.to_excel(writer, sheet_name='Historical Summary', index=False)
    
    def _create_historical_raw_sheet(self, writer: pd.ExcelWriter, data: Dict):
        """Buat sheet raw data historis"""
        raw_data = []
        
        if data.get("result_code") == "1":
            converted_data = data.get("converted_data", {})
            
            for ps_key, device_data in converted_data.items():
                device_info = device_data.get("device_info", {})
                data_points = device_data.get("data_points", [])
                
                for point in data_points:
                    timestamp = point.get("timestamp", "")
                    formatted_timestamp = point.get("formatted_timestamp", "")
                    measurements = point.get("measurements", {})
                    
                    raw_row = {
                        "PS Key": ps_key,
                        "Device SN": device_info.get("device_sn", ""),
                        "Device Name": device_info.get("device_name", ""),
                        "Timestamp": timestamp,
                        "Formatted Timestamp": formatted_timestamp
                    }
                    
                    # Add all measurements
                    for point_id, measurement in measurements.items():
                        raw_row[f"{point_id}_Name"] = measurement.get("name", "")
                        raw_row[f"{point_id}_Value"] = measurement.get("value", "")
                        raw_row[f"{point_id}_Unit"] = measurement.get("unit", "")
                        raw_row[f"{point_id}_Description"] = measurement.get("description", "")
                    
                    raw_data.append(raw_row)
        
        if raw_data:
            df_raw = pd.DataFrame(raw_data)
            df_raw.to_excel(writer, sheet_name='Raw Historical Data', index=False)
    
    def _create_historical_power_sheet(self, writer: pd.ExcelWriter, data: Dict):
        """Buat sheet power data historis"""
        power_data = []
        
        if data.get("result_code") == "1":
            converted_data = data.get("converted_data", {})
            
            for ps_key, device_data in converted_data.items():
                device_info = device_data.get("device_info", {})
                data_points = device_data.get("data_points", [])
                
                for point in data_points:
                    timestamp = point.get("formatted_timestamp", "")
                    measurements = point.get("measurements", {})
                    
                    power_row = {
                        "PS Key": ps_key,
                        "Device SN": device_info.get("device_sn", ""),
                        "Device Name": device_info.get("device_name", ""),
                        "Timestamp": timestamp
                    }
                    
                    # Power measurements
                    power_points = ["p24", "p25", "p14", "p43"]  # Active, Reactive, DC, Apparent
                    for point_id in power_points:
                        if point_id in measurements:
                            measurement = measurements[point_id]
                            power_row[f"{measurement['name']} ({measurement['unit']})"] = measurement["value"]
                    
                    power_data.append(power_row)
        
        if power_data:
            df_power = pd.DataFrame(power_data)
            df_power.to_excel(writer, sheet_name='Power Data', index=False)
    
    def _create_historical_voltage_sheet(self, writer: pd.ExcelWriter, data: Dict):
        """Buat sheet voltage data historis"""
        voltage_data = []
        
        if data.get("result_code") == "1":
            converted_data = data.get("converted_data", {})
            
            for ps_key, device_data in converted_data.items():
                device_info = device_data.get("device_info", {})
                data_points = device_data.get("data_points", [])
                
                for point in data_points:
                    timestamp = point.get("formatted_timestamp", "")
                    measurements = point.get("measurements", {})
                    
                    voltage_row = {
                        "PS Key": ps_key,
                        "Device SN": device_info.get("device_sn", ""),
                        "Device Name": device_info.get("device_name", ""),
                        "Timestamp": timestamp
                    }
                    
                    # Voltage measurements
                    voltage_points = ["p18", "p19", "p20", "p15", "p16", "p17", "p95"]  # Phase voltages, line voltages, bus voltage
                    for point_id in voltage_points:
                        if point_id in measurements:
                            measurement = measurements[point_id]
                            voltage_row[f"{measurement['name']} ({measurement['unit']})"] = measurement["value"]
                    
                    voltage_data.append(voltage_row)
        
        if voltage_data:
            df_voltage = pd.DataFrame(voltage_data)
            df_voltage.to_excel(writer, sheet_name='Voltage Data', index=False)
    
    def _create_historical_current_sheet(self, writer: pd.ExcelWriter, data: Dict):
        """Buat sheet current data historis"""
        current_data = []
        
        if data.get("result_code") == "1":
            converted_data = data.get("converted_data", {})
            
            for ps_key, device_data in converted_data.items():
                device_info = device_data.get("device_info", {})
                data_points = device_data.get("data_points", [])
                
                for point in data_points:
                    timestamp = point.get("formatted_timestamp", "")
                    measurements = point.get("measurements", {})
                    
                    current_row = {
                        "PS Key": ps_key,
                        "Device SN": device_info.get("device_sn", ""),
                        "Device Name": device_info.get("device_name", ""),
                        "Timestamp": timestamp
                    }
                    
                    # Current measurements
                    current_points = ["p21", "p22", "p23"]  # Phase currents
                    for point_id in current_points:
                        if point_id in measurements:
                            measurement = measurements[point_id]
                            current_row[f"{measurement['name']} ({measurement['unit']})"] = measurement["value"]
                    
                    current_data.append(current_row)
        
        if current_data:
            df_current = pd.DataFrame(current_data)
            df_current.to_excel(writer, sheet_name='Current Data', index=False)
    
    def _create_historical_temperature_sheet(self, writer: pd.ExcelWriter, data: Dict):
        """Buat sheet temperature data historis"""
        temperature_data = []
        
        if data.get("result_code") == "1":
            converted_data = data.get("converted_data", {})
            
            for ps_key, device_data in converted_data.items():
                device_info = device_data.get("device_info", {})
                data_points = device_data.get("data_points", [])
                
                for point in data_points:
                    timestamp = point.get("formatted_timestamp", "")
                    measurements = point.get("measurements", {})
                    
                    temp_row = {
                        "PS Key": ps_key,
                        "Device SN": device_info.get("device_sn", ""),
                        "Device Name": device_info.get("device_name", ""),
                        "Timestamp": timestamp
                    }
                    
                    # Temperature measurements
                    temp_points = ["p4", "p33", "p34", "p35", "p36", "p37", "p38"]  # Internal air, module temperatures
                    for point_id in temp_points:
                        if point_id in measurements:
                            measurement = measurements[point_id]
                            temp_row[f"{measurement['name']} ({measurement['unit']})"] = measurement["value"]
                    
                    temperature_data.append(temp_row)
        
        if temperature_data:
            df_temp = pd.DataFrame(temperature_data)
            df_temp.to_excel(writer, sheet_name='Temperature Data', index=False)
    
    def _create_historical_energy_sheet(self, writer: pd.ExcelWriter, data: Dict):
        """Buat sheet energy data historis"""
        energy_data = []
        
        if data.get("result_code") == "1":
            converted_data = data.get("converted_data", {})
            
            for ps_key, device_data in converted_data.items():
                device_info = device_data.get("device_info", {})
                data_points = device_data.get("data_points", [])
                
                for point in data_points:
                    timestamp = point.get("formatted_timestamp", "")
                    measurements = point.get("measurements", {})
                    
                    energy_row = {
                        "PS Key": ps_key,
                        "Device SN": device_info.get("device_sn", ""),
                        "Device Name": device_info.get("device_name", ""),
                        "Timestamp": timestamp
                    }
                    
                    # Energy measurements
                    energy_points = ["p1", "p2", "p87", "p88"]  # Today, Total, Month, Year
                    for point_id in energy_points:
                        if point_id in measurements:
                            measurement = measurements[point_id]
                            energy_row[f"{measurement['name']} ({measurement['unit']})"] = measurement["value"]
                    
                    energy_data.append(energy_row)
        
        if energy_data:
            df_energy = pd.DataFrame(energy_data)
            df_energy.to_excel(writer, sheet_name='Energy Data', index=False)
    
    def _create_historical_mppt_sheet(self, writer: pd.ExcelWriter, data: Dict):
        """Buat sheet MPPT data historis"""
        mppt_data = []
        
        if data.get("result_code") == "1":
            converted_data = data.get("converted_data", {})
            
            for ps_key, device_data in converted_data.items():
                device_info = device_data.get("device_info", {})
                data_points = device_data.get("data_points", [])
                
                for point in data_points:
                    timestamp = point.get("formatted_timestamp", "")
                    measurements = point.get("measurements", {})
                    
                    mppt_row = {
                        "PS Key": ps_key,
                        "Device SN": device_info.get("device_sn", ""),
                        "Device Name": device_info.get("device_name", ""),
                        "Timestamp": timestamp
                    }
                    
                    # MPPT measurements
                    mppt_points = ["p5", "p6", "p7", "p8", "p9", "p10", "p45", "p46", "p47", "p48", "p49", "p50", "p51", "p52", "p53", "p54"]
                    for point_id in mppt_points:
                        if point_id in measurements:
                            measurement = measurements[point_id]
                            mppt_row[f"{measurement['name']} ({measurement['unit']})"] = measurement["value"]
                    
                    mppt_data.append(mppt_row)
        
        if mppt_data:
            df_mppt = pd.DataFrame(mppt_data)
            df_mppt.to_excel(writer, sheet_name='MPPT Data', index=False)
    
    def _create_historical_string_sheet(self, writer: pd.ExcelWriter, data: Dict):
        """Buat sheet string data historis"""
        string_data = []
        
        if data.get("result_code") == "1":
            converted_data = data.get("converted_data", {})
            
            for ps_key, device_data in converted_data.items():
                device_info = device_data.get("device_info", {})
                data_points = device_data.get("data_points", [])
                
                for point in data_points:
                    timestamp = point.get("formatted_timestamp", "")
                    measurements = point.get("measurements", {})
                    
                    string_row = {
                        "PS Key": ps_key,
                        "Device SN": device_info.get("device_sn", ""),
                        "Device Name": device_info.get("device_name", ""),
                        "Timestamp": timestamp
                    }
                    
                    # String measurements
                    string_points = ["p96", "p97", "p98", "p99", "p100", "p101", "p102", "p103", "p104", "p105"]
                    for point_id in string_points:
                        if point_id in measurements:
                            measurement = measurements[point_id]
                            string_row[f"{measurement['name']} ({measurement['unit']})"] = measurement["value"]
                    
                    string_data.append(string_row)
        
        if string_data:
            df_string = pd.DataFrame(string_data)
            df_string.to_excel(writer, sheet_name='String Data', index=False)
    
    def _create_executive_summary_sheet(self, writer: pd.ExcelWriter, data: Dict):
        """Buat sheet executive summary"""
        summary_data = []
        
        # Extract data dari comprehensive_data
        plant_info = data.get("plant_info", {})
        devices_data = data.get("devices_data", {})
        realtime_data = data.get("realtime_data", {})
        energy_daily = data.get("energy_daily", {})
        energy_monthly = data.get("energy_monthly", {})
        energy_yearly = data.get("energy_yearly", {})
        
        # Calculate totals
        total_capacity = 0
        total_energy_today = 0
        total_income_today = 0
        total_co2_reduced = 0
        active_plants = 0
        active_devices = 0
        
        # Process plant data
        if plant_info.get("result_code") == "1":
            plants = plant_info.get("result_data", {}).get("pageList", [])
            active_plants = len(plants)
            
            for plant in plants:
                # Handle capacity
                capacity_value = plant.get("total_capcity", {}).get("value", "0")
                try:
                    capacity = float(capacity_value) if capacity_value != "--" else 0
                except (ValueError, TypeError):
                    capacity = 0
                total_capacity += capacity
                
                # Handle energy
                energy_value = plant.get("today_energy", {}).get("value", "0")
                try:
                    energy = float(energy_value) if energy_value != "--" else 0
                except (ValueError, TypeError):
                    energy = 0
                total_energy_today += energy
                
                # Handle income
                income_value = plant.get("today_income", {}).get("value", "0")
                try:
                    income = float(income_value) if income_value != "--" else 0
                except (ValueError, TypeError):
                    income = 0
                total_income_today += income
                
                # Handle CO2
                co2_value = plant.get("co2_reduce", {}).get("value", "0")
                try:
                    co2 = float(co2_value) if co2_value != "--" else 0
                except (ValueError, TypeError):
                    co2 = 0
                total_co2_reduced += co2
        
        # Process device data
        if devices_data.get("result_code") == "1":
            devices = devices_data.get("result_data", {}).get("pageList", [])
            active_devices = len([d for d in devices if d.get("dev_status") == "1"])
        
        summary_row = {
            "Metric": "Total Capacity (kWp)",
            "Value": total_capacity,
            "Unit": "kWp"
        }
        summary_data.append(summary_row)
        
        summary_row = {
            "Metric": "Total Energy Today",
            "Value": total_energy_today,
            "Unit": "kWh"
        }
        summary_data.append(summary_row)
        
        summary_row = {
            "Metric": "Total Income Today",
            "Value": total_income_today,
            "Unit": "IDR"
        }
        summary_data.append(summary_row)
        
        summary_row = {
            "Metric": "Total CO2 Reduced Today",
            "Value": total_co2_reduced,
            "Unit": "kg"
        }
        summary_data.append(summary_row)
        
        summary_row = {
            "Metric": "Active Plants",
            "Value": active_plants,
            "Unit": "Count"
        }
        summary_data.append(summary_row)
        
        summary_row = {
            "Metric": "Active Devices",
            "Value": active_devices,
            "Unit": "Count"
        }
        summary_data.append(summary_row)
        
        df_summary = pd.DataFrame(summary_data)
        df_summary.to_excel(writer, sheet_name='Executive Summary', index=False)
        
        # Auto-adjust column widths
        worksheet = writer.sheets['Executive Summary']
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
    
    def _create_plant_performance_sheet(self, writer: pd.ExcelWriter, data: Dict):
        """Buat sheet plant performance"""
        performance_data = []
        
        plant_info = data.get("plant_info", {})
        
        if plant_info.get("result_code") == "1":
            plants = plant_info.get("result_data", {}).get("pageList", [])
            
            for plant in plants:
                performance_row = {
                    "Plant ID": plant.get("ps_id", ""),
                    "Plant Name": plant.get("ps_name", ""),
                    "Location": plant.get("ps_location", ""),
                    "Capacity": f"{plant.get('total_capcity', {}).get('value', '')} {plant.get('total_capcity', {}).get('unit', '')}",
                    "Total Energy": f"{plant.get('total_energy', {}).get('value', '')} {plant.get('total_energy', {}).get('unit', '')}",
                    "Today Energy": f"{plant.get('today_energy', {}).get('value', '')} {plant.get('today_energy', {}).get('unit', '')}",
                    "Current Power": f"{plant.get('curr_power', {}).get('value', '')} {plant.get('curr_power', {}).get('unit', '')}",
                    "Today Income": f"{plant.get('today_income', {}).get('value', '')} {plant.get('today_income', {}).get('unit', '')}",
                    "Total Income": f"{plant.get('total_income', {}).get('value', '')} {plant.get('total_income', {}).get('unit', '')}",
                    "CO2 Reduced": f"{plant.get('co2_reduce', {}).get('value', '')} {plant.get('co2_reduce', {}).get('unit', '')}",
                    "Status": plant.get("ps_status", ""),
                    "Fault Count": plant.get("fault_count", ""),
                    "Alarm Count": plant.get("alarm_count", ""),
                    "Install Date": plant.get("install_date", "")
                }
                performance_data.append(performance_row)
        
        if performance_data:
            df_performance = pd.DataFrame(performance_data)
            df_performance.to_excel(writer, sheet_name='Plant Performance', index=False)
    
    def _create_device_performance_sheet(self, writer: pd.ExcelWriter, data: Dict):
        """Buat sheet device performance"""
        performance_data = []
        
        devices_data = data.get("devices_data", {})
        
        if devices_data.get("result_code") == "1":
            devices = devices_data.get("result_data", {}).get("pageList", [])
            
            for device in devices:
                performance_row = {
                    "Plant ID": device.get("ps_id", ""),
                    "Device SN": device.get("device_sn", ""),
                    "Device Name": device.get("device_name", ""),
                    "Device Type": device.get("type_name", ""),
                    "Device Model": device.get("device_model_code", ""),
                    "Factory": device.get("factory_name", ""),
                    "Status": device.get("dev_status", ""),
                    "Fault Status": device.get("dev_fault_status", ""),
                    "Grid Connection Date": device.get("grid_connection_date", ""),
                    "Last Update": device.get("rel_time", ""),
                    "PS Key": device.get("ps_key", "")
                }
                performance_data.append(performance_row)
        
        if performance_data:
            df_performance = pd.DataFrame(performance_data)
            df_performance.to_excel(writer, sheet_name='Device Performance', index=False)
    
    def _create_realtime_data_sheet(self, writer: pd.ExcelWriter, data: Dict):
        """Buat sheet realtime data"""
        realtime_data = []
        
        realtime_response = data.get("realtime_data", {})
        
        if realtime_response.get("result_code") == "1":
            result_data = realtime_response.get("result_data", {})
            device_points = result_data.get("device_point_list", [])
            
            for point in device_points:
                realtime_row = {
                    "PS Key": point.get("ps_key", ""),
                    "Point ID": point.get("point_id", ""),
                    "Value": point.get("value", ""),
                    "Unit": point.get("unit", ""),
                    "Timestamp": point.get("timestamp", "")
                }
                realtime_data.append(realtime_row)
        else:
            realtime_row = {
                "PS Key": "Error",
                "Point ID": "Error",
                "Value": realtime_response.get("result_msg", "Unknown error"),
                "Unit": "",
                "Timestamp": ""
            }
            realtime_data.append(realtime_row)
        
        if realtime_data:
            df_realtime = pd.DataFrame(realtime_data)
            df_realtime.to_excel(writer, sheet_name='Realtime Data', index=False)
    
    def _create_daily_energy_sheet(self, writer: pd.ExcelWriter, data: Dict):
        """Buat sheet daily energy data"""
        energy_data = []
        
        energy_response = data.get("energy_daily", {})
        
        if energy_response.get("result_code") == "1":
            result_data = energy_response.get("result_data", {})
            # Process daily energy data
            energy_row = {
                "Status": "Success",
                "Message": "Daily energy data retrieved",
                "Data": str(result_data)
            }
            energy_data.append(energy_row)
        else:
            energy_row = {
                "Status": "Error",
                "Message": energy_response.get("result_msg", "Unknown error"),
                "Data": ""
            }
            energy_data.append(energy_row)
        
        if energy_data:
            df_energy = pd.DataFrame(energy_data)
            df_energy.to_excel(writer, sheet_name='Daily Energy', index=False)
    
    def _create_monthly_energy_sheet(self, writer: pd.ExcelWriter, data: Dict):
        """Buat sheet monthly energy data"""
        energy_data = []
        
        energy_response = data.get("energy_monthly", {})
        
        if energy_response.get("result_code") == "1":
            result_data = energy_response.get("result_data", {})
            energy_row = {
                "Status": "Success",
                "Message": "Monthly energy data retrieved",
                "Data": str(result_data)
            }
            energy_data.append(energy_row)
        else:
            energy_row = {
                "Status": "Error",
                "Message": energy_response.get("result_msg", "Unknown error"),
                "Data": ""
            }
            energy_data.append(energy_row)
        
        if energy_data:
            df_energy = pd.DataFrame(energy_data)
            df_energy.to_excel(writer, sheet_name='Monthly Energy', index=False)
    
    def _create_yearly_energy_sheet(self, writer: pd.ExcelWriter, data: Dict):
        """Buat sheet yearly energy data"""
        energy_data = []
        
        energy_response = data.get("energy_yearly", {})
        
        if energy_response.get("result_code") == "1":
            result_data = energy_response.get("result_data", {})
            energy_row = {
                "Status": "Success",
                "Message": "Yearly energy data retrieved",
                "Data": str(result_data)
            }
            energy_data.append(energy_row)
        else:
            energy_row = {
                "Status": "Error",
                "Message": energy_response.get("result_msg", "Unknown error"),
                "Data": ""
            }
            energy_data.append(energy_row)
        
        if energy_data:
            df_energy = pd.DataFrame(energy_data)
            df_energy.to_excel(writer, sheet_name='Yearly Energy', index=False)
    
    def _create_minute_power_sheet(self, writer: pd.ExcelWriter, data: Dict):
        """Buat sheet minute power data"""
        power_data = []
        
        power_response = data.get("power_minute", {})
        
        if power_response.get("result_code") == "1":
            result_data = power_response.get("result_data", {})
            power_row = {
                "Status": "Success",
                "Message": "Minute power data retrieved",
                "Data": str(result_data)
            }
            power_data.append(power_row)
        else:
            power_row = {
                "Status": "Error",
                "Message": power_response.get("result_msg", "Unknown error"),
                "Data": ""
            }
            power_data.append(power_row)
        
        if power_data:
            df_power = pd.DataFrame(power_data)
            df_power.to_excel(writer, sheet_name='Minute Power Data', index=False)
    
    def _create_raw_data_sheet(self, writer: pd.ExcelWriter, data: Dict):
        """Buat sheet raw data"""
        raw_data = []
        
        for key, value in data.items():
            if key != "timestamp":
                raw_row = {
                    "Data Type": key,
                    "Status": value.get("result_code", "N/A") if isinstance(value, dict) else "N/A",
                    "Message": value.get("result_msg", "N/A") if isinstance(value, dict) else "N/A",
                    "Raw Data": str(value)[:500] + "..." if len(str(value)) > 500 else str(value)
                }
                raw_data.append(raw_row)
        
        if raw_data:
            df_raw = pd.DataFrame(raw_data)
            df_raw.to_excel(writer, sheet_name='Raw Data', index=False)
    
    def _create_plant_summary_sheet(self, writer: pd.ExcelWriter, plants_data: List[Dict]):
        """Buat sheet summary plant"""
        summary_data = []
        
        for plant in plants_data:
            plant_info = plant.get("plant_info", {})
            monitoring_data = plant.get("monitoring_data", {})
            
            summary_row = {
                "Plant ID": plant_info.get("ps_id", ""),
                "Plant Name": plant_info.get("ps_name", ""),
                "Location": plant_info.get("ps_location", ""),
                "Total Capacity": f"{plant_info.get('total_capcity', {}).get('value', '')} {plant_info.get('total_capcity', {}).get('unit', '')}",
                "Total Energy": f"{plant_info.get('total_energy', {}).get('value', '')} {plant_info.get('total_energy', {}).get('unit', '')}",
                "Today Energy": f"{plant_info.get('today_energy', {}).get('value', '')} {plant_info.get('today_energy', {}).get('unit', '')}",
                "Current Power": f"{plant_info.get('curr_power', {}).get('value', '')} {plant_info.get('curr_power', {}).get('unit', '')}",
                "Today Income": f"{plant_info.get('today_income', {}).get('value', '')} {plant_info.get('today_income', {}).get('unit', '')}",
                "Total Income": f"{plant_info.get('total_income', {}).get('value', '')} {plant_info.get('total_income', {}).get('unit', '')}",
                "CO2 Reduce": f"{plant_info.get('co2_reduce', {}).get('value', '')} {plant_info.get('co2_reduce', {}).get('unit', '')}",
                "Status": plant_info.get("ps_status", ""),
                "Fault Count": plant_info.get("fault_count", ""),
                "Alarm Count": plant_info.get("alarm_count", ""),
                "Install Date": plant_info.get("install_date", ""),
                "Timestamp": plant.get("timestamp", "")
            }
            
            summary_data.append(summary_row)
        
        df_summary = pd.DataFrame(summary_data)
        df_summary.to_excel(writer, sheet_name='Plant Summary', index=False)
        
        # Auto-adjust column widths
        worksheet = writer.sheets['Plant Summary']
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
    
    def _create_plant_monitoring_sheet(self, writer: pd.ExcelWriter, plants_data: List[Dict]):
        """Buat sheet data monitoring plant"""
        monitoring_data = []
        
        for plant in plants_data:
            plant_info = plant.get("plant_info", {})
            monitoring = plant.get("monitoring_data", {})
            
            if monitoring.get("result_code") == "1":
                data = monitoring.get("result_data", {})
                monitoring_row = {
                    "Plant ID": plant_info.get("ps_id", ""),
                    "Plant Name": plant_info.get("ps_name", ""),
                    "Monitoring Data": str(data)
                }
                monitoring_data.append(monitoring_row)
            else:
                monitoring_row = {
                    "Plant ID": plant_info.get("ps_id", ""),
                    "Plant Name": plant_info.get("ps_name", ""),
                    "Monitoring Data": f"Error: {monitoring.get('result_msg', 'Unknown error')}"
                }
                monitoring_data.append(monitoring_row)
        
        if monitoring_data:
            df_monitoring = pd.DataFrame(monitoring_data)
            df_monitoring.to_excel(writer, sheet_name='Monitoring Data', index=False)
    
    def _create_plant_realtime_sheet(self, writer: pd.ExcelWriter, plants_data: List[Dict]):
        """Buat sheet data realtime plant"""
        realtime_data = []
        
        for plant in plants_data:
            plant_info = plant.get("plant_info", {})
            realtime = plant.get("realtime_data", {})
            
            if realtime.get("result_code") == "1":
                data = realtime.get("result_data", {})
                realtime_row = {
                    "Plant ID": plant_info.get("ps_id", ""),
                    "Plant Name": plant_info.get("ps_name", ""),
                    "Realtime Data": str(data)
                }
                realtime_data.append(realtime_row)
            else:
                realtime_row = {
                    "Plant ID": plant_info.get("ps_id", ""),
                    "Plant Name": plant_info.get("ps_name", ""),
                    "Realtime Data": f"Error: {realtime.get('result_msg', 'Unknown error')}"
                }
                realtime_data.append(realtime_row)
        
        if realtime_data:
            df_realtime = pd.DataFrame(realtime_data)
            df_realtime.to_excel(writer, sheet_name='Plant Realtime Data', index=False)
    
    def _create_plant_energy_sheet(self, writer: pd.ExcelWriter, plants_data: List[Dict]):
        """Buat sheet data energi plant"""
        energy_data = []
        
        for plant in plants_data:
            plant_info = plant.get("plant_info", {})
            energy = plant.get("energy_data", {})
            
            if energy.get("result_code") == "1":
                data = energy.get("result_data", {})
                energy_row = {
                    "Plant ID": plant_info.get("ps_id", ""),
                    "Plant Name": plant_info.get("ps_name", ""),
                    "Energy Data": str(data)
                }
                energy_data.append(energy_row)
            else:
                energy_row = {
                    "Plant ID": plant_info.get("ps_id", ""),
                    "Plant Name": plant_info.get("ps_name", ""),
                    "Energy Data": f"Error: {energy.get('result_msg', 'Unknown error')}"
                }
                energy_data.append(energy_row)
        
        if energy_data:
            df_energy = pd.DataFrame(energy_data)
            df_energy.to_excel(writer, sheet_name='Plant Energy Data', index=False)
    
    def _create_plant_income_sheet(self, writer: pd.ExcelWriter, plants_data: List[Dict]):
        """Buat sheet data pendapatan plant"""
        income_data = []
        
        for plant in plants_data:
            plant_info = plant.get("plant_info", {})
            income = plant.get("income_data", {})
            
            if income.get("result_code") == "1":
                data = income.get("result_data", {})
                income_row = {
                    "Plant ID": plant_info.get("ps_id", ""),
                    "Plant Name": plant_info.get("ps_name", ""),
                    "Income Data": str(data)
                }
                income_data.append(income_row)
            else:
                income_row = {
                    "Plant ID": plant_info.get("ps_id", ""),
                    "Plant Name": plant_info.get("ps_name", ""),
                    "Income Data": f"Error: {income.get('result_msg', 'Unknown error')}"
                }
                income_data.append(income_row)
        
        if income_data:
            df_income = pd.DataFrame(income_data)
            df_income.to_excel(writer, sheet_name='Plant Income Data', index=False)
    
    def _create_plant_devices_sheet(self, writer: pd.ExcelWriter, plants_data: List[Dict]):
        """Buat sheet data device per plant"""
        devices_data = []
        
        for plant in plants_data:
            plant_info = plant.get("plant_info", {})
            devices = plant.get("devices_data", {})
            
            if devices.get("result_code") == "1":
                page_list = devices.get("result_data", {}).get("pageList", [])
                for device in page_list:
                    device_row = {
                        "Plant ID": plant_info.get("ps_id", ""),
                        "Plant Name": plant_info.get("ps_name", ""),
                        "Device SN": device.get("device_sn", ""),
                        "Device Name": device.get("device_name", ""),
                        "Device Type": device.get("type_name", ""),
                        "Device Model": device.get("device_model_code", ""),
                        "Device Status": device.get("dev_status", ""),
                        "Fault Status": device.get("dev_fault_status", "")
                    }
                    devices_data.append(device_row)
            else:
                device_row = {
                    "Plant ID": plant_info.get("ps_id", ""),
                    "Plant Name": plant_info.get("ps_name", ""),
                    "Device SN": "Error",
                    "Device Name": f"Error: {devices.get('result_msg', 'Unknown error')}",
                    "Device Type": "",
                    "Device Model": "",
                    "Device Status": "",
                    "Fault Status": ""
                }
                devices_data.append(device_row)
        
        if devices_data:
            df_devices = pd.DataFrame(devices_data)
            df_devices.to_excel(writer, sheet_name='Plant Devices', index=False)
    
    def _create_plant_detail_sheet(self, writer: pd.ExcelWriter, plants_data: List[Dict]):
        """Buat sheet data detail per plant"""
        detail_data = []
        
        for plant in plants_data:
            plant_info = plant.get("plant_info", {})
            
            # Flatten semua data untuk plant ini
            detail_row = {"Plant ID": plant_info.get("ps_id", "")}
            
            # Tambahkan data plant info
            for key, value in plant_info.items():
                detail_row[f"Info_{key}"] = value
            
            # Tambahkan data monitoring
            monitoring_data = plant.get("monitoring_data", {})
            detail_row["Monitoring_Status"] = monitoring_data.get("result_code", "")
            detail_row["Monitoring_Message"] = monitoring_data.get("result_msg", "")
            if monitoring_data.get("result_data"):
                detail_row["Monitoring_Data"] = str(monitoring_data["result_data"])
            
            # Tambahkan data realtime
            realtime_data = plant.get("realtime_data", {})
            detail_row["Realtime_Status"] = realtime_data.get("result_code", "")
            detail_row["Realtime_Message"] = realtime_data.get("result_msg", "")
            if realtime_data.get("result_data"):
                detail_row["Realtime_Data"] = str(realtime_data["result_data"])
            
            # Tambahkan data energi
            energy_data = plant.get("energy_data", {})
            detail_row["Energy_Status"] = energy_data.get("result_code", "")
            detail_row["Energy_Message"] = energy_data.get("result_msg", "")
            if energy_data.get("result_data"):
                detail_row["Energy_Data"] = str(energy_data["result_data"])
            
            # Tambahkan data pendapatan
            income_data = plant.get("income_data", {})
            detail_row["Income_Status"] = income_data.get("result_code", "")
            detail_row["Income_Message"] = income_data.get("result_msg", "")
            if income_data.get("result_data"):
                detail_row["Income_Data"] = str(income_data["result_data"])
            
            # Tambahkan data device
            devices_data = plant.get("devices_data", {})
            detail_row["Devices_Status"] = devices_data.get("result_code", "")
            detail_row["Devices_Message"] = devices_data.get("result_msg", "")
            if devices_data.get("result_data"):
                detail_row["Devices_Data"] = str(devices_data["result_data"])
            
            detail_data.append(detail_row)
        
        if detail_data:
            df_detail = pd.DataFrame(detail_data)
            df_detail.to_excel(writer, sheet_name='Plant Detail Data', index=False)
    
    def _create_device_summary_sheet(self, writer: pd.ExcelWriter, devices_data: List[Dict]):
        """Buat sheet summary device"""
        summary_data = []
        
        for device in devices_data:
            device_info = device.get("device_info", {})
            realtime_data = device.get("realtime_data", {})
            energy_data = device.get("energy_data", {})
            alarm_data = device.get("alarm_data", {})
            
            summary_row = {
                "Device SN": device_info.get("device_sn", ""),
                "Device Name": device_info.get("device_name", ""),
                "Device Type": device_info.get("type_name", ""),
                "Factory": device_info.get("factory_name", ""),
                "Model": device_info.get("device_model_code", ""),
                "Status": device_info.get("dev_status", ""),
                "Fault Status": device_info.get("dev_fault_status", ""),
                "Grid Connection Date": device_info.get("grid_connection_date", ""),
                "Last Update": device_info.get("rel_time", ""),
                "Timestamp": device.get("timestamp", "")
            }
            
            summary_data.append(summary_row)
        
        df_summary = pd.DataFrame(summary_data)
        df_summary.to_excel(writer, sheet_name='Device Summary', index=False)
        
        # Auto-adjust column widths
        worksheet = writer.sheets['Device Summary']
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
    
    def _create_device_realtime_sheet(self, writer: pd.ExcelWriter, devices_data: List[Dict]):
        """Buat sheet data realtime device"""
        realtime_data = []
        
        for device in devices_data:
            device_info = device.get("device_info", {})
            realtime = device.get("realtime_data", {})
            
            if realtime.get("result_code") == "1":
                data = realtime.get("result_data", {})
                realtime_row = {
                    "Device SN": device_info.get("device_sn", ""),
                    "Device Name": device_info.get("device_name", ""),
                    "Realtime Data": str(data)
                }
                realtime_data.append(realtime_row)
            else:
                realtime_row = {
                    "Device SN": device_info.get("device_sn", ""),
                    "Device Name": device_info.get("device_name", ""),
                    "Realtime Data": f"Error: {realtime.get('result_msg', 'Unknown error')}"
                }
                realtime_data.append(realtime_row)
        
        if realtime_data:
            df_realtime = pd.DataFrame(realtime_data)
            df_realtime.to_excel(writer, sheet_name='Realtime Data', index=False)
    
    def _create_device_energy_sheet(self, writer: pd.ExcelWriter, devices_data: List[Dict]):
        """Buat sheet data energi device"""
        energy_data = []
        
        for device in devices_data:
            device_info = device.get("device_info", {})
            energy = device.get("energy_data", {})
            
            if energy.get("result_code") == "1":
                data = energy.get("result_data", {})
                energy_row = {
                    "Device SN": device_info.get("device_sn", ""),
                    "Device Name": device_info.get("device_name", ""),
                    "Energy Data": str(data)
                }
                energy_data.append(energy_row)
            else:
                energy_row = {
                    "Device SN": device_info.get("device_sn", ""),
                    "Device Name": device_info.get("device_name", ""),
                    "Energy Data": f"Error: {energy.get('result_msg', 'Unknown error')}"
                }
                energy_data.append(energy_row)
        
        if energy_data:
            df_energy = pd.DataFrame(energy_data)
            df_energy.to_excel(writer, sheet_name='Energy Data', index=False)
    
    def _create_device_alarm_sheet(self, writer: pd.ExcelWriter, devices_data: List[Dict]):
        """Buat sheet data alarm device"""
        alarm_data = []
        
        for device in devices_data:
            device_info = device.get("device_info", {})
            alarm = device.get("alarm_data", {})
            
            if alarm.get("result_code") == "1":
                data = alarm.get("result_data", {})
                alarm_row = {
                    "Device SN": device_info.get("device_sn", ""),
                    "Device Name": device_info.get("device_name", ""),
                    "Alarm Data": str(data)
                }
                alarm_data.append(alarm_row)
            else:
                alarm_row = {
                    "Device SN": device_info.get("device_sn", ""),
                    "Device Name": device_info.get("device_name", ""),
                    "Alarm Data": f"Error: {alarm.get('result_msg', 'Unknown error')}"
                }
                alarm_data.append(alarm_row)
        
        if alarm_data:
            df_alarm = pd.DataFrame(alarm_data)
            df_alarm.to_excel(writer, sheet_name='Alarm Data', index=False)
    
    def _create_device_detail_sheet(self, writer: pd.ExcelWriter, devices_data: List[Dict]):
        """Buat sheet data detail per device"""
        detail_data = []
        
        for device in devices_data:
            device_info = device.get("device_info", {})
            
            # Flatten semua data untuk device ini
            detail_row = {"Device SN": device_info.get("device_sn", "")}
            
            # Tambahkan data device info
            for key, value in device_info.items():
                detail_row[f"Info_{key}"] = value
            
            # Tambahkan data realtime
            realtime_data = device.get("realtime_data", {})
            detail_row["Realtime_Status"] = realtime_data.get("result_code", "")
            detail_row["Realtime_Message"] = realtime_data.get("result_msg", "")
            if realtime_data.get("result_data"):
                detail_row["Realtime_Data"] = str(realtime_data["result_data"])
            
            # Tambahkan data energi
            energy_data = device.get("energy_data", {})
            detail_row["Energy_Status"] = energy_data.get("result_code", "")
            detail_row["Energy_Message"] = energy_data.get("result_msg", "")
            if energy_data.get("result_data"):
                detail_row["Energy_Data"] = str(energy_data["result_data"])
            
            # Tambahkan data alarm
            alarm_data = device.get("alarm_data", {})
            detail_row["Alarm_Status"] = alarm_data.get("result_code", "")
            detail_row["Alarm_Message"] = alarm_data.get("result_msg", "")
            if alarm_data.get("result_data"):
                detail_row["Alarm_Data"] = str(alarm_data["result_data"])
            
            detail_data.append(detail_row)
        
        if detail_data:
            df_detail = pd.DataFrame(detail_data)
            df_detail.to_excel(writer, sheet_name='Detail Data', index=False)
    
    def _create_summary_sheet(self, writer: pd.ExcelWriter, stations_data: List[Dict]):
        """Buat sheet summary"""
        summary_data = []
        
        for station in stations_data:
            station_id = station.get("station_id", "")
            station_info = station.get("station_info", {})
            realtime_data = station.get("realtime_data", {})
            energy_data = station.get("energy_data", {})
            
            # Extract data dari response
            info_data = station_info.get("data", {})
            realtime_data_clean = realtime_data.get("data", {})
            energy_data_clean = energy_data.get("data", {})
            
            summary_row = {
                "Station ID": station_id,
                "Station Name": info_data.get("stationName", ""),
                "Station Type": info_data.get("stationType", ""),
                "Capacity (kW)": info_data.get("capacity", ""),
                "Status": info_data.get("status", ""),
                "Current Power (kW)": realtime_data_clean.get("currentPower", ""),
                "Daily Energy (kWh)": energy_data_clean.get("dailyEnergy", ""),
                "Monthly Energy (kWh)": energy_data_clean.get("monthlyEnergy", ""),
                "Total Energy (kWh)": energy_data_clean.get("totalEnergy", ""),
                "Last Update": station.get("timestamp", "")
            }
            
            summary_data.append(summary_row)
        
        df_summary = pd.DataFrame(summary_data)
        df_summary.to_excel(writer, sheet_name='Summary', index=False)
        
        # Auto-adjust column widths
        worksheet = writer.sheets['Summary']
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
    
    def _create_realtime_sheet(self, writer: pd.ExcelWriter, stations_data: List[Dict]):
        """Buat sheet data realtime"""
        realtime_data = []
        
        for station in stations_data:
            station_id = station.get("station_id", "")
            realtime = station.get("realtime_data", {})
            data = realtime.get("data", {})
            
            if data:
                realtime_row = {
                    "Station ID": station_id,
                    "Current Power (kW)": data.get("currentPower", ""),
                    "Voltage (V)": data.get("voltage", ""),
                    "Current (A)": data.get("current", ""),
                    "Frequency (Hz)": data.get("frequency", ""),
                    "Temperature (°C)": data.get("temperature", ""),
                    "Efficiency (%)": data.get("efficiency", ""),
                    "Timestamp": data.get("timestamp", "")
                }
                realtime_data.append(realtime_row)
        
        if realtime_data:
            df_realtime = pd.DataFrame(realtime_data)
            df_realtime.to_excel(writer, sheet_name='Realtime Data', index=False)
    
    def _create_energy_sheet(self, writer: pd.ExcelWriter, stations_data: List[Dict]):
        """Buat sheet data energi"""
        energy_data = []
        
        for station in stations_data:
            station_id = station.get("station_id", "")
            energy = station.get("energy_data", {})
            data = energy.get("data", {})
            
            if data:
                energy_row = {
                    "Station ID": station_id,
                    "Daily Energy (kWh)": data.get("dailyEnergy", ""),
                    "Monthly Energy (kWh)": data.get("monthlyEnergy", ""),
                    "Yearly Energy (kWh)": data.get("yearlyEnergy", ""),
                    "Total Energy (kWh)": data.get("totalEnergy", ""),
                    "Date": data.get("date", "")
                }
                energy_data.append(energy_row)
        
        if energy_data:
            df_energy = pd.DataFrame(energy_data)
            df_energy.to_excel(writer, sheet_name='Energy Data', index=False)
    
    def _create_weather_sheet(self, writer: pd.ExcelWriter, stations_data: List[Dict]):
        """Buat sheet data cuaca"""
        weather_data = []
        
        for station in stations_data:
            station_id = station.get("station_id", "")
            weather = station.get("weather_data", {})
            data = weather.get("data", {})
            
            if data:
                weather_row = {
                    "Station ID": station_id,
                    "Temperature (°C)": data.get("temperature", ""),
                    "Humidity (%)": data.get("humidity", ""),
                    "Wind Speed (m/s)": data.get("windSpeed", ""),
                    "Wind Direction": data.get("windDirection", ""),
                    "Pressure (hPa)": data.get("pressure", ""),
                    "Irradiance (W/m²)": data.get("irradiance", ""),
                    "Timestamp": data.get("timestamp", "")
                }
                weather_data.append(weather_row)
        
        if weather_data:
            df_weather = pd.DataFrame(weather_data)
            df_weather.to_excel(writer, sheet_name='Weather Data', index=False)
    
    def _create_detail_sheet(self, writer: pd.ExcelWriter, stations_data: List[Dict]):
        """Buat sheet data detail per stasiun"""
        detail_data = []
        
        for station in stations_data:
            station_id = station.get("station_id", "")
            
            # Flatten semua data untuk stasiun ini
            detail_row = {"Station ID": station_id}
            
            # Tambahkan data info
            station_info = station.get("station_info", {})
            if "data" in station_info:
                for key, value in station_info["data"].items():
                    detail_row[f"Info_{key}"] = value
            
            # Tambahkan data realtime
            realtime_data = station.get("realtime_data", {})
            if "data" in realtime_data:
                for key, value in realtime_data["data"].items():
                    detail_row[f"Realtime_{key}"] = value
            
            # Tambahkan data energi
            energy_data = station.get("energy_data", {})
            if "data" in energy_data:
                for key, value in energy_data["data"].items():
                    detail_row[f"Energy_{key}"] = value
            
            # Tambahkan data cuaca
            weather_data = station.get("weather_data", {})
            if "data" in weather_data:
                for key, value in weather_data["data"].items():
                    detail_row[f"Weather_{key}"] = value
            
            detail_data.append(detail_row)
        
        if detail_data:
            df_detail = pd.DataFrame(detail_data)
            df_detail.to_excel(writer, sheet_name='Detail Data', index=False)
    
    def export_raw_data(self, stations_data: List[Dict]) -> str:
        """
        Export data mentah ke Excel (satu sheet dengan semua data)
        
        Args:
            stations_data: List data stasiun
            
        Returns:
            Path file Excel yang dibuat
        """
        if not stations_data:
            print("Tidak ada data untuk di-export")
            return None
        
        # Flatten semua data
        flattened_data = []
        
        for station in stations_data:
            flattened_row = {
                "station_id": station.get("station_id", ""),
                "timestamp": station.get("timestamp", ""),
                "raw_data": str(station)  # Convert ke string untuk Excel
            }
            flattened_data.append(flattened_row)
        
        df = pd.DataFrame(flattened_data)
        
        # Buat timestamp untuk nama file
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"isolarcloud_raw_data_{timestamp}.xlsx"
        
        df.to_excel(filename, index=False)
        print(f"Data mentah berhasil di-export ke: {filename}")
        return filename
