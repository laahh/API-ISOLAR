"""
Hybrid exporter untuk menyimpan data ke Excel atau Database
"""
import pandas as pd
from typing import List, Dict, Any, Optional
from datetime import datetime
import os

# Import Excel exporter
from excel_exporter import ExcelExporter

# Import Database exporter
from database_exporter import DatabaseExporter

class HybridExporter:
    """Class untuk export data ke Excel atau Database"""
    
    def __init__(self, output_file: str = "isolarcloud_data.xlsx", database_url: str = None):
        self.output_file = output_file
        self.excel_exporter = ExcelExporter(output_file)
        self.database_exporter = DatabaseExporter(database_url)
    
    def export_devices_data(self, devices_data: List[Dict], export_to: str = "both") -> Dict[str, Any]:
        """
        Export data device ke Excel dan/atau Database
        
        Args:
            devices_data: List data device
            export_to: "excel", "database", atau "both"
            
        Returns:
            Dict dengan hasil export
        """
        if not devices_data:
            print("Tidak ada data untuk di-export")
            return {"success": False, "message": "No data to export"}
        
        results = {
            "success": True,
            "excel_file": None,
            "database_success": False,
            "message": ""
        }
        
        try:
            # Export ke Excel
            if export_to in ["excel", "both"]:
                print("📊 Mengekspor data ke Excel...")
                excel_file = self.excel_exporter.export_devices_data(devices_data)
                if excel_file:
                    results["excel_file"] = excel_file
                    print(f"✅ Data berhasil diekspor ke Excel: {excel_file}")
                else:
                    print("❌ Gagal mengekspor data ke Excel")
                    if export_to == "excel":
                        results["success"] = False
                        results["message"] = "Failed to export to Excel"
                        return results
            
            # Export ke Database
            if export_to in ["database", "both"]:
                print("🗄️ Menyimpan data ke Database...")
                db_success = self.database_exporter.export_devices_data(devices_data)
                results["database_success"] = db_success
                if db_success:
                    print("✅ Data berhasil disimpan ke Database")
                else:
                    print("❌ Gagal menyimpan data ke Database")
                    if export_to == "database":
                        results["success"] = False
                        results["message"] = "Failed to export to Database"
                        return results
            
            # Set success message
            if export_to == "both":
                if results["excel_file"] and results["database_success"]:
                    results["message"] = "Data berhasil diekspor ke Excel dan Database"
                elif results["excel_file"]:
                    results["message"] = "Data berhasil diekspor ke Excel, gagal ke Database"
                elif results["database_success"]:
                    results["message"] = "Data berhasil disimpan ke Database, gagal ke Excel"
                else:
                    results["success"] = False
                    results["message"] = "Gagal mengekspor data ke Excel dan Database"
            elif export_to == "excel":
                results["message"] = "Data berhasil diekspor ke Excel" if results["excel_file"] else "Gagal mengekspor data ke Excel"
            elif export_to == "database":
                results["message"] = "Data berhasil disimpan ke Database" if results["database_success"] else "Gagal menyimpan data ke Database"
            
            return results
            
        except Exception as e:
            print(f"❌ Error dalam export: {str(e)}")
            return {
                "success": False,
                "message": f"Export error: {str(e)}"
            }
    
    def export_plants_monitoring_data(self, plants_data: List[Dict], export_to: str = "both") -> Dict[str, Any]:
        """
        Export data monitoring plant ke Excel dan/atau Database
        
        Args:
            plants_data: List data monitoring plant
            export_to: "excel", "database", atau "both"
            
        Returns:
            Dict dengan hasil export
        """
        if not plants_data:
            print("Tidak ada data untuk di-export")
            return {"success": False, "message": "No data to export"}
        
        results = {
            "success": True,
            "excel_file": None,
            "database_success": False,
            "message": ""
        }
        
        try:
            # Export ke Excel
            if export_to in ["excel", "both"]:
                print("📊 Mengekspor data monitoring ke Excel...")
                excel_file = self.excel_exporter.export_plants_monitoring_data(plants_data)
                if excel_file:
                    results["excel_file"] = excel_file
                    print(f"✅ Data monitoring berhasil diekspor ke Excel: {excel_file}")
                else:
                    print("❌ Gagal mengekspor data monitoring ke Excel")
                    if export_to == "excel":
                        results["success"] = False
                        results["message"] = "Failed to export monitoring data to Excel"
                        return results
            
            # Export ke Database
            if export_to in ["database", "both"]:
                print("🗄️ Menyimpan data monitoring ke Database...")
                db_success = self.database_exporter.export_plants_monitoring_data(plants_data)
                results["database_success"] = db_success
                if db_success:
                    print("✅ Data monitoring berhasil disimpan ke Database")
                else:
                    print("❌ Gagal menyimpan data monitoring ke Database")
                    if export_to == "database":
                        results["success"] = False
                        results["message"] = "Failed to export monitoring data to Database"
                        return results
            
            # Set success message
            if export_to == "both":
                if results["excel_file"] and results["database_success"]:
                    results["message"] = "Data monitoring berhasil diekspor ke Excel dan Database"
                elif results["excel_file"]:
                    results["message"] = "Data monitoring berhasil diekspor ke Excel, gagal ke Database"
                elif results["database_success"]:
                    results["message"] = "Data monitoring berhasil disimpan ke Database, gagal ke Excel"
                else:
                    results["success"] = False
                    results["message"] = "Gagal mengekspor data monitoring ke Excel dan Database"
            elif export_to == "excel":
                results["message"] = "Data monitoring berhasil diekspor ke Excel" if results["excel_file"] else "Gagal mengekspor data monitoring ke Excel"
            elif export_to == "database":
                results["message"] = "Data monitoring berhasil disimpan ke Database" if results["database_success"] else "Gagal menyimpan data monitoring ke Database"
            
            return results
            
        except Exception as e:
            print(f"❌ Error dalam export monitoring data: {str(e)}")
            return {
                "success": False,
                "message": f"Export monitoring error: {str(e)}"
            }
    
    def export_comprehensive_report(self, comprehensive_data: Dict, export_to: str = "both") -> Dict[str, Any]:
        """
        Export data report komprehensif ke Excel dan/atau Database
        
        Args:
            comprehensive_data: Data report komprehensif
            export_to: "excel", "database", atau "both"
            
        Returns:
            Dict dengan hasil export
        """
        results = {
            "success": True,
            "excel_file": None,
            "database_success": False,
            "message": ""
        }
        
        try:
            # Export ke Excel
            if export_to in ["excel", "both"]:
                print("📊 Mengekspor report komprehensif ke Excel...")
                excel_file = self.excel_exporter.export_comprehensive_report(comprehensive_data)
                if excel_file:
                    results["excel_file"] = excel_file
                    print(f"✅ Report komprehensif berhasil diekspor ke Excel: {excel_file}")
                else:
                    print("❌ Gagal mengekspor report komprehensif ke Excel")
                    if export_to == "excel":
                        results["success"] = False
                        results["message"] = "Failed to export comprehensive report to Excel"
                        return results
            
            # Export ke Database
            if export_to in ["database", "both"]:
                print("🗄️ Menyimpan report komprehensif ke Database...")
                db_success = self.database_exporter.export_comprehensive_report(comprehensive_data)
                results["database_success"] = db_success
                if db_success:
                    print("✅ Report komprehensif berhasil disimpan ke Database")
                else:
                    print("❌ Gagal menyimpan report komprehensif ke Database")
                    if export_to == "database":
                        results["success"] = False
                        results["message"] = "Failed to export comprehensive report to Database"
                        return results
            
            # Set success message
            if export_to == "both":
                if results["excel_file"] and results["database_success"]:
                    results["message"] = "Report komprehensif berhasil diekspor ke Excel dan Database"
                elif results["excel_file"]:
                    results["message"] = "Report komprehensif berhasil diekspor ke Excel, gagal ke Database"
                elif results["database_success"]:
                    results["message"] = "Report komprehensif berhasil disimpan ke Database, gagal ke Excel"
                else:
                    results["success"] = False
                    results["message"] = "Gagal mengekspor report komprehensif ke Excel dan Database"
            elif export_to == "excel":
                results["message"] = "Report komprehensif berhasil diekspor ke Excel" if results["excel_file"] else "Gagal mengekspor report komprehensif ke Excel"
            elif export_to == "database":
                results["message"] = "Report komprehensif berhasil disimpan ke Database" if results["database_success"] else "Gagal menyimpan report komprehensif ke Database"
            
            return results
            
        except Exception as e:
            print(f"❌ Error dalam export comprehensive report: {str(e)}")
            return {
                "success": False,
                "message": f"Export comprehensive report error: {str(e)}"
            }
    
    def export_historical_minute_data(self, historical_data: Dict, export_to: str = "both") -> Dict[str, Any]:
        """
        Export data historis per menit ke Excel dan/atau Database
        
        Args:
            historical_data: Data historis per menit
            export_to: "excel", "database", atau "both"
            
        Returns:
            Dict dengan hasil export
        """
        results = {
            "success": True,
            "excel_file": None,
            "database_success": False,
            "message": ""
        }
        
        try:
            # Export ke Excel
            if export_to in ["excel", "both"]:
                print("📊 Mengekspor data historis ke Excel...")
                excel_file = self.excel_exporter.export_historical_minute_data(historical_data)
                if excel_file:
                    results["excel_file"] = excel_file
                    print(f"✅ Data historis berhasil diekspor ke Excel: {excel_file}")
                else:
                    print("❌ Gagal mengekspor data historis ke Excel")
                    if export_to == "excel":
                        results["success"] = False
                        results["message"] = "Failed to export historical data to Excel"
                        return results
            
            # Export ke Database
            if export_to in ["database", "both"]:
                print("🗄️ Menyimpan data historis ke Database...")
                db_success = self.database_exporter.export_historical_minute_data(historical_data)
                results["database_success"] = db_success
                if db_success:
                    print("✅ Data historis berhasil disimpan ke Database")
                else:
                    print("❌ Gagal menyimpan data historis ke Database")
                    if export_to == "database":
                        results["success"] = False
                        results["message"] = "Failed to export historical data to Database"
                        return results
            
            # Set success message
            if export_to == "both":
                if results["excel_file"] and results["database_success"]:
                    results["message"] = "Data historis berhasil diekspor ke Excel dan Database"
                elif results["excel_file"]:
                    results["message"] = "Data historis berhasil diekspor ke Excel, gagal ke Database"
                elif results["database_success"]:
                    results["message"] = "Data historis berhasil disimpan ke Database, gagal ke Excel"
                else:
                    results["success"] = False
                    results["message"] = "Gagal mengekspor data historis ke Excel dan Database"
            elif export_to == "excel":
                results["message"] = "Data historis berhasil diekspor ke Excel" if results["excel_file"] else "Gagal mengekspor data historis ke Excel"
            elif export_to == "database":
                results["message"] = "Data historis berhasil disimpan ke Database" if results["database_success"] else "Gagal menyimpan data historis ke Database"
            
            return results
            
        except Exception as e:
            print(f"❌ Error dalam export historical data: {str(e)}")
            return {
                "success": False,
                "message": f"Export historical data error: {str(e)}"
            }
    
    def get_database_summary(self, summary_type: str = "plants") -> List[Dict]:
        """
        Get summary data dari database
        
        Args:
            summary_type: "plants", "devices", atau "historical"
            
        Returns:
            List data summary
        """
        try:
            if summary_type == "plants":
                return self.database_exporter.get_plant_summary()
            elif summary_type == "devices":
                return self.database_exporter.get_device_summary()
            elif summary_type == "historical":
                return self.database_exporter.get_historical_data_summary()
            else:
                print(f"❌ Summary type tidak valid: {summary_type}")
                return []
        except Exception as e:
            print(f"❌ Error mengambil summary data: {str(e)}")
            return []
    
    def test_database_connection(self) -> bool:
        """Test koneksi database"""
        return self.database_exporter.db_manager.test_connection()
