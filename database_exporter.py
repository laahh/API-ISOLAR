"""
Database exporter untuk menyimpan data dari API iSolarCloud ke database
"""
import json
from typing import List, Dict, Any, Optional
from datetime import datetime
from database_models import (
    DatabaseManager, Plant, Device, PlantMonitoring, PlantRealtime, 
    PlantEnergy, PlantIncome, DeviceRealtime, DeviceEnergy, DeviceAlarm,
    HistoricalData, ComprehensiveReport, PowerGenerationReport, PowerGenerationSummary
)

class DatabaseExporter:
    """Class untuk export data ke database"""
    
    def __init__(self, database_url: str = None):
        self.db_manager = DatabaseManager(database_url)
        self.db_manager.create_tables()
    
    def export_devices_data(self, devices_data: List[Dict]) -> bool:
        """
        Export data device ke database
        
        Args:
            devices_data: List data device
            
        Returns:
            True jika berhasil, False jika gagal
        """
        if not devices_data:
            print("Tidak ada data untuk di-export")
            return False
        
        session = self.db_manager.get_session()
        try:
            for device_data in devices_data:
                device_info = device_data.get("device_info", {})
                realtime_data = device_data.get("realtime_data", {})
                energy_data = device_data.get("energy_data", {})
                alarm_data = device_data.get("alarm_data", {})
                
                # Simpan atau update device
                device_sn = device_info.get("device_sn", "")
                if not device_sn:
                    continue
                
                device = session.query(Device).filter(Device.device_sn == device_sn).first()
                if not device:
                    device = Device()
                    session.add(device)
                
                # Update device info
                device.device_sn = device_sn
                device.device_name = device_info.get("device_name", "")
                device.device_type = device_info.get("type_name", "")
                device.device_model_code = device_info.get("device_model_code", "")
                device.factory_name = device_info.get("factory_name", "")
                device.dev_status = device_info.get("dev_status", "")
                device.dev_fault_status = device_info.get("dev_fault_status", "")
                device.grid_connection_date = device_info.get("grid_connection_date", "")
                device.rel_time = device_info.get("rel_time", "")
                device.ps_key = device_info.get("ps_key", "")
                device.ps_id = device_info.get("ps_id")
                device.updated_at = datetime.utcnow()
                
                # Simpan realtime data
                if realtime_data:
                    realtime_record = DeviceRealtime()
                    realtime_record.device_sn = device_sn
                    realtime_record.result_code = realtime_data.get("result_code", "")
                    realtime_record.result_msg = realtime_data.get("result_msg", "")
                    realtime_record.realtime_data = json.dumps(realtime_data.get("result_data", {}))
                    realtime_record.timestamp = datetime.utcnow()
                    session.add(realtime_record)
                
                # Simpan energy data
                if energy_data:
                    energy_record = DeviceEnergy()
                    energy_record.device_sn = device_sn
                    energy_record.result_code = energy_data.get("result_code", "")
                    energy_record.result_msg = energy_data.get("result_msg", "")
                    energy_record.energy_data = json.dumps(energy_data.get("result_data", {}))
                    energy_record.timestamp = datetime.utcnow()
                    session.add(energy_record)
                
                # Simpan alarm data
                if alarm_data:
                    alarm_record = DeviceAlarm()
                    alarm_record.device_sn = device_sn
                    alarm_record.result_code = alarm_data.get("result_code", "")
                    alarm_record.result_msg = alarm_data.get("result_msg", "")
                    alarm_record.alarm_data = json.dumps(alarm_data.get("result_data", {}))
                    alarm_record.timestamp = datetime.utcnow()
                    session.add(alarm_record)
            
            session.commit()
            print(f"✅ Data device berhasil disimpan ke database ({len(devices_data)} device)")
            return True
            
        except Exception as e:
            session.rollback()
            print(f"❌ Error menyimpan data device: {str(e)}")
            return False
        finally:
            self.db_manager.close_session(session)
    
    def export_plants_monitoring_data(self, plants_data: List[Dict]) -> bool:
        """
        Export data monitoring plant ke database
        
        Args:
            plants_data: List data monitoring plant
            
        Returns:
            True jika berhasil, False jika gagal
        """
        if not plants_data:
            print("Tidak ada data untuk di-export")
            return False
        
        session = self.db_manager.get_session()
        try:
            for plant_data in plants_data:
                plant_info = plant_data.get("plant_info", {})
                monitoring_data = plant_data.get("monitoring_data", {})
                realtime_data = plant_data.get("realtime_data", {})
                energy_data = plant_data.get("energy_data", {})
                income_data = plant_data.get("income_data", {})
                devices_data = plant_data.get("devices_data", {})
                
                # Simpan atau update plant
                ps_id = plant_info.get("ps_id")
                if not ps_id:
                    continue
                
                plant = session.query(Plant).filter(Plant.ps_id == ps_id).first()
                if not plant:
                    plant = Plant()
                    session.add(plant)
                
                # Update plant info
                plant.ps_id = ps_id
                plant.ps_name = plant_info.get("ps_name", "")
                plant.ps_location = plant_info.get("ps_location", "")
                plant.ps_status = plant_info.get("ps_status", "")
                
                # Handle capacity
                capacity_info = plant_info.get("total_capcity", {})
                plant.total_capacity_value = self._safe_float(capacity_info.get("value", "0"))
                plant.total_capacity_unit = capacity_info.get("unit", "")
                
                # Handle energy
                total_energy_info = plant_info.get("total_energy", {})
                plant.total_energy_value = self._safe_float(total_energy_info.get("value", "0"))
                plant.total_energy_unit = total_energy_info.get("unit", "")
                
                today_energy_info = plant_info.get("today_energy", {})
                plant.today_energy_value = self._safe_float(today_energy_info.get("value", "0"))
                plant.today_energy_unit = today_energy_info.get("unit", "")
                
                # Handle power
                curr_power_info = plant_info.get("curr_power", {})
                plant.curr_power_value = self._safe_float(curr_power_info.get("value", "0"))
                plant.curr_power_unit = curr_power_info.get("unit", "")
                
                # Handle income
                today_income_info = plant_info.get("today_income", {})
                plant.today_income_value = self._safe_float(today_income_info.get("value", "0"))
                plant.today_income_unit = today_income_info.get("unit", "")
                
                total_income_info = plant_info.get("total_income", {})
                plant.total_income_value = self._safe_float(total_income_info.get("value", "0"))
                plant.total_income_unit = total_income_info.get("unit", "")
                
                # Handle CO2
                co2_info = plant_info.get("co2_reduce", {})
                plant.co2_reduce_value = self._safe_float(co2_info.get("value", "0"))
                plant.co2_reduce_unit = co2_info.get("unit", "")
                
                plant.fault_count = plant_info.get("fault_count", 0)
                plant.alarm_count = plant_info.get("alarm_count", 0)
                plant.install_date = plant_info.get("install_date", "")
                plant.updated_at = datetime.utcnow()
                
                # Simpan monitoring data
                if monitoring_data:
                    monitoring_record = PlantMonitoring()
                    monitoring_record.ps_id = ps_id
                    monitoring_record.result_code = monitoring_data.get("result_code", "")
                    monitoring_record.result_msg = monitoring_data.get("result_msg", "")
                    monitoring_record.monitoring_data = json.dumps(monitoring_data.get("result_data", {}))
                    monitoring_record.timestamp = datetime.utcnow()
                    session.add(monitoring_record)
                
                # Simpan realtime data
                if realtime_data:
                    realtime_record = PlantRealtime()
                    realtime_record.ps_id = ps_id
                    realtime_record.result_code = realtime_data.get("result_code", "")
                    realtime_record.result_msg = realtime_data.get("result_msg", "")
                    realtime_record.realtime_data = json.dumps(realtime_data.get("result_data", {}))
                    realtime_record.timestamp = datetime.utcnow()
                    session.add(realtime_record)
                
                # Simpan energy data
                if energy_data:
                    energy_record = PlantEnergy()
                    energy_record.ps_id = ps_id
                    energy_record.result_code = energy_data.get("result_code", "")
                    energy_record.result_msg = energy_data.get("result_msg", "")
                    energy_record.energy_data = json.dumps(energy_data.get("result_data", {}))
                    energy_record.timestamp = datetime.utcnow()
                    session.add(energy_record)
                
                # Simpan income data
                if income_data:
                    income_record = PlantIncome()
                    income_record.ps_id = ps_id
                    income_record.result_code = income_data.get("result_code", "")
                    income_record.result_msg = income_data.get("result_msg", "")
                    income_record.income_data = json.dumps(income_data.get("result_data", {}))
                    income_record.timestamp = datetime.utcnow()
                    session.add(income_record)
                
                # Simpan devices data
                if devices_data and devices_data.get("result_code") == "1":
                    page_list = devices_data.get("result_data", {}).get("pageList", [])
                    for device_info in page_list:
                        device_sn = device_info.get("device_sn", "")
                        if not device_sn:
                            continue
                        
                        device = session.query(Device).filter(Device.device_sn == device_sn).first()
                        if not device:
                            device = Device()
                            session.add(device)
                        
                        device.device_sn = device_sn
                        device.device_name = device_info.get("device_name", "")
                        device.device_type = device_info.get("type_name", "")
                        device.device_model_code = device_info.get("device_model_code", "")
                        device.factory_name = device_info.get("factory_name", "")
                        device.dev_status = device_info.get("dev_status", "")
                        device.dev_fault_status = device_info.get("dev_fault_status", "")
                        device.grid_connection_date = device_info.get("grid_connection_date", "")
                        device.rel_time = device_info.get("rel_time", "")
                        device.ps_key = device_info.get("ps_key", "")
                        device.ps_id = ps_id
                        device.updated_at = datetime.utcnow()
            
            session.commit()
            print(f"✅ Data monitoring plant berhasil disimpan ke database ({len(plants_data)} plant)")
            return True
            
        except Exception as e:
            session.rollback()
            print(f"❌ Error menyimpan data monitoring plant: {str(e)}")
            return False
        finally:
            self.db_manager.close_session(session)
    
    def export_comprehensive_report(self, comprehensive_data: Dict) -> bool:
        """
        Export data report komprehensif ke database
        
        Args:
            comprehensive_data: Data report komprehensif
            
        Returns:
            True jika berhasil, False jika gagal
        """
        session = self.db_manager.get_session()
        try:
            # Extract ps_id dari data
            plant_info = comprehensive_data.get("plant_info", {})
            ps_id = None
            
            if plant_info.get("result_code") == "1":
                plants = plant_info.get("result_data", {}).get("pageList", [])
                if plants:
                    ps_id = plants[0].get("ps_id")
            
            if not ps_id:
                print("❌ Tidak dapat menentukan Plant ID dari data")
                return False
            
            # Simpan report komprehensif
            report_record = ComprehensiveReport()
            report_record.ps_id = ps_id
            report_record.report_type = "comprehensive"
            report_record.report_data = json.dumps(comprehensive_data)
            report_record.timestamp = datetime.utcnow()
            session.add(report_record)
            
            session.commit()
            print(f"✅ Report komprehensif berhasil disimpan ke database untuk Plant ID: {ps_id}")
            return True
            
        except Exception as e:
            session.rollback()
            print(f"❌ Error menyimpan report komprehensif: {str(e)}")
            return False
        finally:
            self.db_manager.close_session(session)
    
    def export_historical_minute_data(self, historical_data: Dict) -> bool:
        """
        Export data historis per menit ke database
        
        Args:
            historical_data: Data historis per menit
            
        Returns:
            True jika berhasil, False jika gagal
        """
        if historical_data.get("result_code") != "1":
            print(f"❌ Error dalam data historis: {historical_data.get('result_msg', 'Unknown error')}")
            return False
        
        session = self.db_manager.get_session()
        try:
            converted_data = historical_data.get("converted_data", {})
            records_count = 0
            
            for ps_key, device_data in converted_data.items():
                device_info = device_data.get("device_info", {})
                data_points = device_data.get("data_points", [])
                
                device_sn = device_info.get("device_sn", "")
                device_name = device_info.get("device_name", "")
                
                for point in data_points:
                    timestamp = point.get("timestamp", "")
                    formatted_timestamp = point.get("formatted_timestamp", "")
                    measurements = point.get("measurements", {})
                    
                    if not timestamp:
                        continue
                    
                    # Parse timestamp
                    try:
                        if isinstance(timestamp, str) and len(timestamp) >= 14:
                            # Format: YYYYMMDDHHMMSS
                            dt = datetime.strptime(timestamp[:14], "%Y%m%d%H%M%S")
                        else:
                            dt = datetime.utcnow()
                    except:
                        dt = datetime.utcnow()
                    
                    # Buat record historis
                    hist_record = HistoricalData()
                    hist_record.ps_key = ps_key
                    hist_record.device_sn = device_sn
                    hist_record.device_name = device_name
                    hist_record.timestamp = dt
                    hist_record.formatted_timestamp = formatted_timestamp
                    
                    # Extract measurements berdasarkan point ID
                    self._extract_measurements(hist_record, measurements)
                    
                    # Simpan raw measurements
                    hist_record.raw_measurements = json.dumps(measurements)
                    
                    session.add(hist_record)
                    records_count += 1
            
            session.commit()
            print(f"✅ Data historis per menit berhasil disimpan ke database ({records_count} records)")
            return True
            
        except Exception as e:
            session.rollback()
            print(f"❌ Error menyimpan data historis: {str(e)}")
            return False
        finally:
            self.db_manager.close_session(session)

    def export_plants_list(self, plants_response: Dict) -> bool:
        """
        Simpan hasil /getPowerStationList ke tabel isolar_plants (upsert by ps_id).
        """
        if not plants_response or plants_response.get("result_code") != "1":
            print(f"❌ Response tidak valid: {plants_response.get('result_msg', 'Unknown error')}")
            return False

        page_list = plants_response.get("result_data", {}).get("pageList", [])
        if not page_list:
            print("Tidak ada data plant pada response")
            return False

        session = self.db_manager.get_session()
        try:
            from database_models import Plant
            import json
            from datetime import datetime

            for plant_info in page_list:
                ps_id = plant_info.get("ps_id")
                if not ps_id:
                    continue

                plant = session.query(Plant).filter(Plant.ps_id == ps_id).first()
                if not plant:
                    plant = Plant()
                    session.add(plant)

                # Map field utama
                plant.ps_id = ps_id
                plant.ps_name = plant_info.get("ps_name") or ""
                plant.ps_location = plant_info.get("ps_location") or ""
                plant.ps_status = str(plant_info.get("ps_status")) if plant_info.get("ps_status") is not None else ""

                # Kapasitas
                total_cap = (plant_info.get("total_capcity") or {})
                plant.total_capacity_value = self._safe_float(total_cap.get("value"))
                plant.total_capacity_unit = total_cap.get("unit") or ""

                # Energi total & hari ini
                total_energy = (plant_info.get("total_energy") or {})
                plant.total_energy_value = self._safe_float(total_energy.get("value"))
                plant.total_energy_unit = total_energy.get("unit") or ""

                today_energy = (plant_info.get("today_energy") or {})
                plant.today_energy_value = self._safe_float(today_energy.get("value"))
                plant.today_energy_unit = today_energy.get("unit") or ""

                # Daya saat ini
                curr_power = (plant_info.get("curr_power") or {})
                plant.curr_power_value = self._safe_float(curr_power.get("value"))
                plant.curr_power_unit = curr_power.get("unit") or ""

                # Income
                today_income = (plant_info.get("today_income") or {})
                plant.today_income_value = self._safe_float(today_income.get("value"))
                plant.today_income_unit = today_income.get("unit") or ""

                total_income = (plant_info.get("total_income") or {})
                plant.total_income_value = self._safe_float(total_income.get("value"))
                plant.total_income_unit = total_income.get("unit") or ""

                # CO2
                co2 = (plant_info.get("co2_reduce") or {})
                plant.co2_reduce_value = self._safe_float(co2.get("value"))
                plant.co2_reduce_unit = co2.get("unit") or ""

                # Counter & tanggal
                plant.fault_count = plant_info.get("fault_count") or 0
                plant.alarm_count = plant_info.get("alarm_count") or 0
                plant.install_date = plant_info.get("install_date") or ""

                # Geografi & meta
                plant.latitude = self._safe_float(plant_info.get("latitude"))
                plant.longitude = self._safe_float(plant_info.get("longitude"))
                plant.ps_current_time_zone = plant_info.get("ps_current_time_zone") or ""
                plant.ps_type = plant_info.get("ps_type")
                plant.share_type = str(plant_info.get("share_type")) if plant_info.get("share_type") is not None else None
                plant.valid_flag = plant_info.get("valid_flag")
                plant.province_name = plant_info.get("province_name") or ""
                plant.city_name = plant_info.get("city_name") or ""
                plant.district_name = plant_info.get("district_name") or ""
                plant.grid_connection_status = plant_info.get("grid_connection_status")
                plant.grid_connection_time = str(plant_info.get("grid_connection_time")) if plant_info.get("grid_connection_time") is not None else ""
                plant.build_status = plant_info.get("build_status")
                plant.connect_type = plant_info.get("connect_type")

                # Raw JSON untuk memastikan semua field tersimpan
                plant.raw_data = json.dumps(plant_info, ensure_ascii=False)

                plant.updated_at = datetime.utcnow()

            session.commit()
            print(f"✅ Berhasil simpan/update {len(page_list)} plant ke tabel isolar_plants")
            return True

        except Exception as e:
            session.rollback()
            print(f"❌ Error menyimpan plant list: {str(e)}")
            return False
        finally:
            self.db_manager.close_session(session)
    
    def _extract_measurements(self, hist_record: HistoricalData, measurements: Dict):
        """Extract measurements dari data point ke record historis"""
        
        # Power measurements
        power_mapping = {
            "p24": "active_power",
            "p25": "reactive_power", 
            "p14": "dc_power",
            "p43": "apparent_power"
        }
        
        # Voltage measurements
        voltage_mapping = {
            "p18": "phase_a_voltage",
            "p19": "phase_b_voltage",
            "p20": "phase_c_voltage",
            "p15": "line_ab_voltage",
            "p16": "line_bc_voltage",
            "p17": "line_ca_voltage",
            "p95": "bus_voltage"
        }
        
        # Current measurements
        current_mapping = {
            "p21": "phase_a_current",
            "p22": "phase_b_current",
            "p23": "phase_c_current"
        }
        
        # Temperature measurements
        temp_mapping = {
            "p4": "internal_air_temp",
            "p33": "module_temp_1",
            "p34": "module_temp_2",
            "p35": "module_temp_3",
            "p36": "module_temp_4",
            "p37": "module_temp_5",
            "p38": "module_temp_6"
        }
        
        # Energy measurements
        energy_mapping = {
            "p1": "today_energy",
            "p2": "total_energy",
            "p87": "month_energy",
            "p88": "year_energy"
        }
        
        # MPPT measurements
        mppt_mapping = {
            "p5": "mppt_1_voltage", "p6": "mppt_1_current",
            "p7": "mppt_2_voltage", "p8": "mppt_2_current",
            "p9": "mppt_3_voltage", "p10": "mppt_3_current",
            "p45": "mppt_4_voltage", "p46": "mppt_4_current",
            "p47": "mppt_5_voltage", "p48": "mppt_5_current",
            "p49": "mppt_6_voltage", "p50": "mppt_6_current",
            "p51": "mppt_7_voltage", "p52": "mppt_7_current",
            "p53": "mppt_8_voltage", "p54": "mppt_8_current"
        }
        
        # String measurements
        string_mapping = {
            "p96": "string_1_current",
            "p97": "string_2_current",
            "p98": "string_3_current",
            "p99": "string_4_current",
            "p100": "string_5_current",
            "p101": "string_6_current",
            "p102": "string_7_current",
            "p103": "string_8_current",
            "p104": "string_9_current",
            "p105": "string_10_current"
        }
        
        # Apply mappings
        for point_id, measurement in measurements.items():
            value = self._safe_float(measurement.get("value", "0"))
            
            if point_id in power_mapping:
                setattr(hist_record, power_mapping[point_id], value)
            elif point_id in voltage_mapping:
                setattr(hist_record, voltage_mapping[point_id], value)
            elif point_id in current_mapping:
                setattr(hist_record, current_mapping[point_id], value)
            elif point_id in temp_mapping:
                setattr(hist_record, temp_mapping[point_id], value)
            elif point_id in energy_mapping:
                setattr(hist_record, energy_mapping[point_id], value)
            elif point_id in mppt_mapping:
                setattr(hist_record, mppt_mapping[point_id], value)
            elif point_id in string_mapping:
                setattr(hist_record, string_mapping[point_id], value)

    def export_fault_alarm_info(self, fault_response: Dict) -> bool:
        """
        Export hasil getFaultAlarmInfo ke tabel isolar_device_alarm satu baris per fault.
        """
        if not fault_response or fault_response.get("result_code") != "1":
            print(f"❌ Response fault tidak valid: {fault_response.get('result_msg', fault_response.get('error', 'Unknown error'))}")
            return False

        page_list = (fault_response.get("result_data", {}) or {}).get("pageList", [])
        if not page_list:
            print("Tidak ada data fault pada response (0 records)")
            return True

        session = self.db_manager.get_session()
        try:
            from database_models import DeviceAlarm, Device
            import json
            from datetime import datetime

            # Cache ps_key -> device_sn
            pskey_to_sn: Dict[str, str] = {}

            for row in page_list:
                ps_key = row.get("ps_key")
                device_sn = None
                if ps_key:
                    device_sn = pskey_to_sn.get(ps_key)
                    if not device_sn:
                        dev = session.query(Device).filter(Device.ps_key == ps_key).first()
                        if dev:
                            device_sn = dev.device_sn
                            pskey_to_sn[ps_key] = device_sn

                alarm = DeviceAlarm()
                alarm.device_sn = device_sn
                alarm.ps_key = ps_key
                alarm.ps_id = row.get("ps_id")
                alarm.ps_name = row.get("ps_name")
                alarm.device_name = row.get("device_name")
                alarm.device_model_code = row.get("device_model_code")
                alarm.type_name = row.get("type_name")
                alarm.grid_connection_status = row.get("grid_connection_status")

                alarm.fault_code = row.get("fault_code")
                alarm.fault_name = row.get("fault_name")
                alarm.fault_desc = row.get("fault_desc")
                alarm.fault_reason = row.get("fault_reason")
                alarm.fault_type = row.get("fault_type")
                alarm.fault_type_code = row.get("fault_type_code")
                alarm.fault_level = row.get("fault_level")
                alarm.process_status = row.get("process_status")
                alarm.create_time = row.get("create_time")
                alarm.over_time = row.get("over_time")

                alarm.result_code = fault_response.get("result_code")
                alarm.result_msg = fault_response.get("result_msg")
                alarm.alarm_data = json.dumps(row, ensure_ascii=False)
                alarm.timestamp = datetime.utcnow()

                session.add(alarm)

            session.commit()
            print(f"✅ Berhasil simpan {len(page_list)} fault alarms ke isolar_device_alarm")
            return True

        except Exception as e:
            session.rollback()
            print(f"❌ Error menyimpan fault alarms: {str(e)}")
            return False
        finally:
            self.db_manager.close_session(session)
    
    def _safe_float(self, value) -> float:
        """Convert value to float safely"""
        if value is None or value == "" or value == "--":
            return 0.0
        
        try:
            return float(value)
        except (ValueError, TypeError):
            return 0.0
    
    def get_plant_summary(self, ps_id: int = None) -> List[Dict]:
        """Get summary data dari database"""
        session = self.db_manager.get_session()
        try:
            query = session.query(Plant)
            if ps_id:
                query = query.filter(Plant.ps_id == ps_id)
            
            plants = query.all()
            result = []
            
            for plant in plants:
                plant_data = {
                    "ps_id": plant.ps_id,
                    "ps_name": plant.ps_name,
                    "ps_location": plant.ps_location,
                    "ps_status": plant.ps_status,
                    "total_capacity": f"{plant.total_capacity_value} {plant.total_capacity_unit}",
                    "total_energy": f"{plant.total_energy_value} {plant.total_energy_unit}",
                    "today_energy": f"{plant.today_energy_value} {plant.today_energy_unit}",
                    "curr_power": f"{plant.curr_power_value} {plant.curr_power_unit}",
                    "today_income": f"{plant.today_income_value} {plant.today_income_unit}",
                    "total_income": f"{plant.total_income_value} {plant.total_income_unit}",
                    "co2_reduce": f"{plant.co2_reduce_value} {plant.co2_reduce_unit}",
                    "fault_count": plant.fault_count,
                    "alarm_count": plant.alarm_count,
                    "install_date": plant.install_date,
                    "created_at": plant.created_at.isoformat() if plant.created_at else None,
                    "updated_at": plant.updated_at.isoformat() if plant.updated_at else None
                }
                result.append(plant_data)
            
            return result
            
        except Exception as e:
            print(f"❌ Error mengambil data plant: {str(e)}")
            return []
        finally:
            self.db_manager.close_session(session)
    
    def get_device_summary(self, device_sn: str = None) -> List[Dict]:
        """Get summary data device dari database"""
        session = self.db_manager.get_session()
        try:
            query = session.query(Device)
            if device_sn:
                query = query.filter(Device.device_sn == device_sn)
            
            devices = query.all()
            result = []
            
            for device in devices:
                device_data = {
                    "device_sn": device.device_sn,
                    "device_name": device.device_name,
                    "device_type": device.device_type,
                    "device_model_code": device.device_model_code,
                    "factory_name": device.factory_name,
                    "dev_status": device.dev_status,
                    "dev_fault_status": device.dev_fault_status,
                    "grid_connection_date": device.grid_connection_date,
                    "rel_time": device.rel_time,
                    "ps_key": device.ps_key,
                    "ps_id": device.ps_id,
                    "created_at": device.created_at.isoformat() if device.created_at else None,
                    "updated_at": device.updated_at.isoformat() if device.updated_at else None
                }
                result.append(device_data)
            
            return result
            
        except Exception as e:
            print(f"❌ Error mengambil data device: {str(e)}")
            return []
        finally:
            self.db_manager.close_session(session)
    
    def get_historical_data_summary(self, ps_key: str = None, device_sn: str = None, 
                                  start_date: datetime = None, end_date: datetime = None) -> List[Dict]:
        """Get summary data historis dari database"""
        session = self.db_manager.get_session()
        try:
            query = session.query(HistoricalData)
            
            if ps_key:
                query = query.filter(HistoricalData.ps_key == ps_key)
            if device_sn:
                query = query.filter(HistoricalData.device_sn == device_sn)
            if start_date:
                query = query.filter(HistoricalData.timestamp >= start_date)
            if end_date:
                query = query.filter(HistoricalData.timestamp <= end_date)
            
            # Limit untuk performa
            query = query.limit(1000)
            
            records = query.all()
            result = []
            
            for record in records:
                hist_data = {
                    "ps_key": record.ps_key,
                    "device_sn": record.device_sn,
                    "device_name": record.device_name,
                    "timestamp": record.timestamp.isoformat() if record.timestamp else None,
                    "formatted_timestamp": record.formatted_timestamp,
                    "active_power": record.active_power,
                    "reactive_power": record.reactive_power,
                    "dc_power": record.dc_power,
                    "apparent_power": record.apparent_power,
                    "phase_a_voltage": record.phase_a_voltage,
                    "phase_b_voltage": record.phase_b_voltage,
                    "phase_c_voltage": record.phase_c_voltage,
                    "phase_a_current": record.phase_a_current,
                    "phase_b_current": record.phase_b_current,
                    "phase_c_current": record.phase_c_current,
                    "internal_air_temp": record.internal_air_temp,
                    "today_energy": record.today_energy,
                    "total_energy": record.total_energy,
                    "created_at": record.created_at.isoformat() if record.created_at else None
                }
                result.append(hist_data)
            
            return result
            
        except Exception as e:
            print(f"❌ Error mengambil data historis: {str(e)}")
            return []
        finally:
            self.db_manager.close_session(session)

    def export_device_list(self, device_list_response: Dict) -> bool:
        """
        Export hasil getDeviceList ke tabel isolar_devices.
        Upsert berdasarkan device_sn sebagai unique key.
        
        Args:
            device_list_response: Response dari API getDeviceList
            
        Returns:
            True jika berhasil, False jika gagal
        """
        if not device_list_response or device_list_response.get("result_code") != "1":
            print(f"❌ Response device list tidak valid: {device_list_response.get('result_msg', 'Unknown error')}")
            return False

        page_list = device_list_response.get("result_data", {}).get("pageList", [])
        if not page_list:
            print("Tidak ada data device pada response. (0 records saved)")
            return True

        session = self.db_manager.get_session()
        try:
            from database_models import Device
            import json
            from datetime import datetime

            records_count = 0
            for device_info in page_list:
                device_sn = device_info.get("device_sn")
                if not device_sn:
                    continue

                # Upsert berdasarkan device_sn
                device = session.query(Device).filter(Device.device_sn == device_sn).first()
                if not device:
                    device = Device()
                    session.add(device)

                # Map semua field sesuai API specification
                device.device_sn = device_sn
                device.device_name = device_info.get("device_name")
                device.device_type = device_info.get("type_name")  # type_name -> device_type
                device.device_model_code = device_info.get("device_model_code")
                device.factory_name = device_info.get("factory_name")
                device.dev_status = device_info.get("dev_status")
                device.dev_fault_status = device_info.get("dev_fault_status")
                device.rel_time = device_info.get("rel_time")
                device.ps_key = device_info.get("ps_key")
                device.ps_id = device_info.get("ps_id")

                # Field tambahan sesuai API specification
                device.chnnl_id = device_info.get("chnnl_id")
                device.communication_dev_sn = device_info.get("communication_dev_sn")
                device.device_code = device_info.get("device_code")
                device.device_model_id = device_info.get("device_model_id")
                device.device_type_code = device_info.get("device_type")
                device.type_name = device_info.get("type_name")
                device.rel_state = device_info.get("rel_state")
                device.uuid = device_info.get("uuid")

                # Simpan firmware version info sebagai JSON
                firmware_info = device_info.get("firmware_version_info")
                if firmware_info:
                    device.firmware_version_info = json.dumps(firmware_info, ensure_ascii=False)

                # Simpan raw data lengkap
                device.raw_data = json.dumps(device_info, ensure_ascii=False)
                device.updated_at = datetime.utcnow()

                records_count += 1

            session.commit()
            print(f"✅ Berhasil simpan/update {records_count} devices ke tabel isolar_devices")
            return True

        except Exception as e:
            session.rollback()
            print(f"❌ Error menyimpan device list: {str(e)}")
            return False
        finally:
            self.db_manager.close_session(session)

    def export_device_realtime_points(self, response: Dict) -> bool:
        """
        Simpan hasil platform/getDeviceRealTimeData ke tabel isolar_device_realtime_points
        dan kamus ke isolar_point_dictionary.
        """
        if not response or response.get("result_code") != "1":
            print(f"❌ Response realtime tidak valid: {response.get('result_msg', response.get('error', 'Unknown error'))}")
            return False

        result_data = response.get("result_data", {}) or {}
        device_point_list = result_data.get("device_point_list", []) or []
        point_dict = result_data.get("point_dict", []) or []

        session = self.db_manager.get_session()
        try:
            from database_models import DeviceRealtimePoint, PointDictionary
            import json
            from datetime import datetime

            # Simpan kamus point (upsert sederhana berdasarkan device_type+point_id)
            # Catatan: device_type tidak dikirim di point_dict, jadi kami simpan tanpa terkait device_type
            # atau ambil dari konteks pemanggil jika diperlukan.
            for pd in point_dict:
                try:
                    point_id = pd.get("point_id")
                    point_name = pd.get("point_name")
                    point_unit = pd.get("point_unit")
                    if point_id is None:
                        continue
                    # Upsert sederhana: cari kombinasi device_type_code null dan point_id
                    existing = session.query(PointDictionary).filter(
                        PointDictionary.point_id == point_id,
                        PointDictionary.device_type_code == None
                    ).first()
                    if not existing:
                        existing = PointDictionary()
                        session.add(existing)
                    existing.device_type_code = None
                    existing.point_id = point_id
                    existing.point_name = point_name
                    existing.point_unit = point_unit
                except Exception:
                    continue

            saved = 0
            for item in device_point_list:
                dp = item.get("device_point") or {}
                if not dp:
                    continue
                record = DeviceRealtimePoint()
                record.ps_key = dp.get("ps_key")
                record.device_sn = dp.get("device_sn")
                record.device_name = dp.get("device_name")
                record.device_type_code = dp.get("device_type") or None
                record.ps_id = dp.get("ps_id")
                record.device_time = dp.get("device_time")
                record.dev_status = dp.get("dev_status")
                record.dev_fault_status = dp.get("dev_fault_status")
                record.communication_dev_sn = dp.get("communication_dev_sn")

                # Ambil semua kunci yang diawali dengan 'p' sebagai point values
                point_values = {k: v for k, v in dp.items() if isinstance(k, str) and k.startswith('p')}
                record.points_json = json.dumps(point_values, ensure_ascii=False)
                record.timestamp = datetime.utcnow()

                session.add(record)
                saved += 1

            session.commit()
            print(f"✅ Berhasil simpan {saved} realtime device point records")
            return True
        except Exception as e:
            session.rollback()
            print(f"❌ Error menyimpan realtime points: {str(e)}")
            return False
        finally:
            self.db_manager.close_session(session)
    
    def export_power_generation_report(self, report_data: Dict) -> bool:
        """
        Export power generation report ke database
        
        Args:
            report_data: Data power generation report dari API
            
        Returns:
            True jika berhasil, False jika gagal
        """
        if not report_data or report_data.get("result_code") != "1":
            print("Data report tidak valid")
            return False
        
        result_data = report_data.get("result_data", {})
        plant_info = result_data.get("plant_info", {})
        hourly_data = result_data.get("hourly_data", [])
        
        if not plant_info or not hourly_data:
            print("Data plant info atau hourly data tidak ditemukan")
            return False
        
        session = self.db_manager.get_session()
        try:
            ps_id = plant_info.get("ps_id")
            plant_name = plant_info.get("ps_name", "Unknown Plant")
            report_date = plant_info.get("report_date")
            
            if not ps_id or not report_date:
                print("PS ID atau report date tidak ditemukan")
                return False
            
            # Hapus data lama untuk tanggal yang sama (jika ada)
            session.query(PowerGenerationReport).filter(
                PowerGenerationReport.ps_id == ps_id,
                PowerGenerationReport.report_date == report_date
            ).delete()
            
            # Simpan data per jam
            for hour_data in hourly_data:
                report_record = PowerGenerationReport(
                    ps_id=ps_id,
                    plant_name=plant_name,
                    report_date=report_date,
                    report_hour=int(hour_data.get("time", "2025-10-20 00:00").split(" ")[1].split(":")[0]),
                    timestamp=datetime.strptime(f"{report_date} {hour_data.get('time', '00:00').split(' ')[1]}:00", "%Y-%m-%d %H:%M:%S"),
                    installed_power_kwp=float(hour_data.get("installed_power_kwp", 0)),
                    realtime_power_kw=float(hour_data.get("realtime_power_kw", 0)),
                    daily_yield_kwh=float(hour_data.get("daily_yield_kwh", 0)),
                    total_yield_kwh=float(hour_data.get("total_yield_kwh", 0)),
                    daily_equivalent_hours=float(hour_data.get("daily_equivalent_hours", 0)),
                    daily_consumption_kwh=float(hour_data.get("daily_consumption_kwh", 0)),
                    total_power_consumption_kw=float(hour_data.get("total_power_consumption_kw", 0)),
                    raw_data=json.dumps(hour_data)
                )
                session.add(report_record)
            
            # Simpan summary harian
            summary = result_data.get("summary", {})
            summary_record = PowerGenerationSummary(
                ps_id=ps_id,
                plant_name=plant_name,
                report_date=report_date,
                total_daily_yield_kwh=float(summary.get("total_daily_yield", 0)),
                max_realtime_power_kw=float(summary.get("max_realtime_power", 0)),
                avg_realtime_power_kw=float(summary.get("max_realtime_power", 0)) / 24,  # Estimasi rata-rata
                total_daily_equivalent_hours=float(summary.get("total_daily_equivalent_hours", 0)),
                total_daily_consumption_kwh=0,  # Tidak tersedia dari inverter
                total_daily_power_consumption_kw=0  # Tidak tersedia dari inverter
            )
            session.add(summary_record)
            
            session.commit()
            print(f"✅ Power generation report untuk plant {ps_id} pada {report_date} berhasil disimpan ke database")
            return True
            
        except Exception as e:
            session.rollback()
            print(f"❌ Error menyimpan power generation report: {str(e)}")
            return False
        finally:
            self.db_manager.close_session(session)
    
    def export_all_plants_power_generation_report(self, all_plants_report: Dict) -> bool:
        """
        Export power generation report untuk semua plant ke database
        
        Args:
            all_plants_report: Data power generation report untuk semua plant dari API
            
        Returns:
            True jika berhasil, False jika gagal
        """
        if not all_plants_report or all_plants_report.get("result_code") != "1":
            print("Data all plants report tidak valid")
            return False
        
        result_data = all_plants_report.get("result_data", {})
        plants_report = result_data.get("plants_report", [])
        
        if not plants_report:
            print("Tidak ada data plants report")
            return False
        
        success_count = 0
        total_count = len(plants_report)
        
        for plant_report in plants_report:
            # Wrap dalam format yang diharapkan oleh export_power_generation_report
            wrapped_report = {
                "result_code": "1",
                "result_msg": "success",
                "result_data": plant_report
            }
            
            if self.export_power_generation_report(wrapped_report):
                success_count += 1
        
        print(f"✅ Berhasil menyimpan {success_count}/{total_count} plants power generation report ke database")
        return success_count > 0
    
    def get_power_generation_report_summary(self, ps_id: int = None, report_date: str = None) -> List[Dict]:
        """
        Mendapatkan summary power generation report dari database
        
        Args:
            ps_id: Plant ID (opsional)
            report_date: Tanggal report (opsional)
            
        Returns:
            List summary data
        """
        session = self.db_manager.get_session()
        try:
            query = session.query(PowerGenerationSummary)
            
            if ps_id:
                query = query.filter(PowerGenerationSummary.ps_id == ps_id)
            
            if report_date:
                query = query.filter(PowerGenerationSummary.report_date == report_date)
            
            summaries = query.order_by(PowerGenerationSummary.report_date.desc()).limit(50).all()
            
            result = []
            for summary in summaries:
                result.append({
                    "ps_id": summary.ps_id,
                    "plant_name": summary.plant_name,
                    "report_date": summary.report_date,
                    "total_daily_yield_kwh": summary.total_daily_yield_kwh,
                    "max_realtime_power_kw": summary.max_realtime_power_kw,
                    "avg_realtime_power_kw": summary.avg_realtime_power_kw,
                    "total_daily_equivalent_hours": summary.total_daily_equivalent_hours,
                    "created_at": summary.created_at.isoformat() if summary.created_at else None
                })
            
            return result
            
        except Exception as e:
            print(f"❌ Error mengambil power generation report summary: {str(e)}")
            return []
        finally:
            self.db_manager.close_session(session)
    
    def get_power_generation_hourly_data(self, ps_id: int, report_date: str) -> List[Dict]:
        """
        Mendapatkan data power generation per jam dari database
        
        Args:
            ps_id: Plant ID
            report_date: Tanggal report (format: YYYY-MM-DD)
            
        Returns:
            List data per jam
        """
        session = self.db_manager.get_session()
        try:
            hourly_records = session.query(PowerGenerationReport).filter(
                PowerGenerationReport.ps_id == ps_id,
                PowerGenerationReport.report_date == report_date
            ).order_by(PowerGenerationReport.report_hour).all()
            
            result = []
            for record in hourly_records:
                result.append({
                    "plant_name": record.plant_name,
                    "time": f"{report_date} {record.report_hour:02d}:00",
                    "installed_power_kwp": record.installed_power_kwp,
                    "realtime_power_kw": record.realtime_power_kw,
                    "daily_yield_kwh": record.daily_yield_kwh,
                    "total_yield_kwh": record.total_yield_kwh,
                    "daily_equivalent_hours": record.daily_equivalent_hours,
                    "daily_consumption_kwh": record.daily_consumption_kwh,
                    "total_power_consumption_kw": record.total_power_consumption_kw
                })
            
            return result
            
        except Exception as e:
            print(f"❌ Error mengambil hourly data: {str(e)}")
            return []
        finally:
            self.db_manager.close_session(session)
    
    def test_database_connection(self) -> bool:
        """Test koneksi database"""
        return self.db_manager.test_connection()
