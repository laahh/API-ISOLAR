"""
Database models untuk menyimpan data dari API iSolarCloud menggunakan MySQL
"""
from sqlalchemy import create_engine, Column, Integer, String, Float, DateTime, Text, Boolean, ForeignKey, text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship
from sqlalchemy.pool import QueuePool
from datetime import datetime
import os
from config import DatabaseConfig

Base = declarative_base()

class Plant(Base):
    """Model untuk data plant/station iSolarCloud"""
    __tablename__ = 'isolar_plants'
    
    id = Column(String(50), primary_key=True)  # Sesuai dengan struktur yang ada
    name = Column(String(255), nullable=False)  # ps_name -> name
    location = Column(String(255))  # ps_location -> location
    capacity = Column(Float)  # total_capacity_value -> capacity
    status = Column(String(50))  # ps_status -> status
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Kolom tambahan untuk data iSolarCloud (akan ditambahkan jika diperlukan)
    ps_id = Column(Integer, unique=True, nullable=True, index=True)
    ps_name = Column(String(255))
    ps_location = Column(String(500))
    ps_status = Column(String(50))
    total_capacity_value = Column(Float)
    total_capacity_unit = Column(String(20))
    total_energy_value = Column(Float)
    total_energy_unit = Column(String(20))
    today_energy_value = Column(Float)
    today_energy_unit = Column(String(20))
    curr_power_value = Column(Float)
    curr_power_unit = Column(String(20))
    today_income_value = Column(Float)
    today_income_unit = Column(String(20))
    total_income_value = Column(Float)
    total_income_unit = Column(String(20))
    co2_reduce_value = Column(Float)
    co2_reduce_unit = Column(String(20))
    fault_count = Column(Integer, default=0)
    alarm_count = Column(Integer, default=0)
    install_date = Column(String(50))
    
    # Tambahan metadata plant dari getPowerStationList
    latitude = Column(Float)
    longitude = Column(Float)
    ps_current_time_zone = Column(String(50))
    ps_type = Column(Integer)
    share_type = Column(String(10))
    valid_flag = Column(Integer)
    province_name = Column(String(100))
    city_name = Column(String(100))
    district_name = Column(String(100))
    grid_connection_status = Column(Integer)
    grid_connection_time = Column(String(30))
    build_status = Column(Integer)
    connect_type = Column(Integer)
    
    # Simpan data mentah satu baris plant untuk memastikan semua field tersimpan
    raw_data = Column(Text)
    
    # Relationships - dinonaktifkan sementara karena tidak ada foreign key
    # devices = relationship("Device", back_populates="plant")
    # monitoring_data = relationship("PlantMonitoring", back_populates="plant")
    # realtime_data = relationship("PlantRealtime", back_populates="plant")
    # energy_data = relationship("PlantEnergy", back_populates="plant")
    # income_data = relationship("PlantIncome", back_populates="plant")

class Device(Base):
    """Model untuk data device iSolarCloud"""
    __tablename__ = 'isolar_devices'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    device_sn = Column(String(100), unique=True, nullable=False, index=True)
    device_name = Column(String(255))
    device_type = Column(String(100))
    device_model_code = Column(String(100))
    factory_name = Column(String(255))
    dev_status = Column(String(50))
    dev_fault_status = Column(String(50))
    grid_connection_date = Column(String(50))
    rel_time = Column(String(50))
    ps_key = Column(String(100))
    ps_id = Column(Integer)  # Tanpa foreign key constraint untuk sementara
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Field tambahan sesuai API getDeviceList specification
    chnnl_id = Column(Integer)  # Device Channel ID
    communication_dev_sn = Column(String(100))  # Device Communication Device SN
    device_code = Column(Integer)  # Device Address Code
    device_model_id = Column(Integer)  # Device Model ID
    device_type_code = Column(Integer)  # Device Type Code
    type_name = Column(String(100))  # Device Type Name
    rel_state = Column(Integer)  # Device Claim Status (0: Unclaimed; 1: Claimed)
    uuid = Column(Integer)  # Device UUID
    
    # Firmware version info (akan disimpan sebagai JSON)
    firmware_version_info = Column(Text)  # JSON data untuk firmware versions
    
    # Raw data untuk menyimpan response lengkap
    raw_data = Column(Text)  # JSON data dari API response
    
    # Relationships - dinonaktifkan sementara karena tidak ada foreign key
    # plant = relationship("Plant", back_populates="devices")
    # realtime_data = relationship("DeviceRealtime", back_populates="device")
    # energy_data = relationship("DeviceEnergy", back_populates="device")
    # alarm_data = relationship("DeviceAlarm", back_populates="device")
    # historical_data = relationship("HistoricalData", back_populates="device")

class PlantMonitoring(Base):
    """Model untuk data monitoring plant iSolarCloud"""
    __tablename__ = 'isolar_plant_monitoring'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    ps_id = Column(Integer, ForeignKey('isolar_plants.ps_id'))
    result_code = Column(String(10))
    result_msg = Column(Text)
    monitoring_data = Column(Text)  # JSON data
    timestamp = Column(DateTime, default=datetime.utcnow)
    
    # Relationships - dinonaktifkan sementara
    # plant = relationship("Plant", back_populates="monitoring_data")

class PlantRealtime(Base):
    """Model untuk data realtime plant iSolarCloud"""
    __tablename__ = 'isolar_plant_realtime'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    ps_id = Column(Integer, ForeignKey('isolar_plants.ps_id'))
    result_code = Column(String(10))
    result_msg = Column(Text)
    realtime_data = Column(Text)  # JSON data
    timestamp = Column(DateTime, default=datetime.utcnow)
    
    # Relationships - dinonaktifkan sementara
    # plant = relationship("Plant", back_populates="realtime_data")

class PlantEnergy(Base):
    """Model untuk data energi plant iSolarCloud"""
    __tablename__ = 'isolar_plant_energy'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    ps_id = Column(Integer, ForeignKey('isolar_plants.ps_id'))
    result_code = Column(String(10))
    result_msg = Column(Text)
    energy_data = Column(Text)  # JSON data
    timestamp = Column(DateTime, default=datetime.utcnow)
    
    # Relationships - dinonaktifkan sementara
    # plant = relationship("Plant", back_populates="energy_data")

class PlantIncome(Base):
    """Model untuk data pendapatan plant iSolarCloud"""
    __tablename__ = 'isolar_plant_income'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    ps_id = Column(Integer, ForeignKey('isolar_plants.ps_id'))
    result_code = Column(String(10))
    result_msg = Column(Text)
    income_data = Column(Text)  # JSON data
    timestamp = Column(DateTime, default=datetime.utcnow)
    
    # Relationships - dinonaktifkan sementara
    # plant = relationship("Plant", back_populates="income_data")

class DeviceRealtime(Base):
    """Model untuk data realtime device iSolarCloud"""
    __tablename__ = 'isolar_device_realtime'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    device_sn = Column(String(100), ForeignKey('isolar_devices.device_sn'))
    result_code = Column(String(10))
    result_msg = Column(Text)
    realtime_data = Column(Text)  # JSON data
    timestamp = Column(DateTime, default=datetime.utcnow)
    
    # Relationships - dinonaktifkan sementara
    # device = relationship("Device", back_populates="realtime_data")

class DeviceEnergy(Base):
    """Model untuk data energi device iSolarCloud"""
    __tablename__ = 'isolar_device_energy'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    device_sn = Column(String(100), ForeignKey('isolar_devices.device_sn'))
    result_code = Column(String(10))
    result_msg = Column(Text)
    energy_data = Column(Text)  # JSON data
    timestamp = Column(DateTime, default=datetime.utcnow)
    
    # Relationships - dinonaktifkan sementara
    # device = relationship("Device", back_populates="energy_data")

class DeviceAlarm(Base):
    """Model untuk data alarm device iSolarCloud"""
    __tablename__ = 'isolar_device_alarm'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    device_sn = Column(String(100), ForeignKey('isolar_devices.device_sn'), index=True)
    ps_key = Column(String(100), index=True)
    ps_id = Column(Integer, index=True)
    ps_name = Column(String(255))
    device_name = Column(String(255))
    device_model_code = Column(String(100))
    type_name = Column(String(100))
    grid_connection_status = Column(Integer)
    
    fault_code = Column(String(100), index=True)
    fault_name = Column(String(255))
    fault_desc = Column(Text)
    fault_reason = Column(String(255))
    fault_type = Column(Integer)
    fault_type_code = Column(Integer)
    fault_level = Column(Integer)
    process_status = Column(Integer)
    create_time = Column(String(25))
    over_time = Column(String(25))
    
    result_code = Column(String(10))
    result_msg = Column(Text)
    alarm_data = Column(Text)  # JSON raw row
    timestamp = Column(DateTime, default=datetime.utcnow)
    
    # Relationships - dinonaktifkan sementara
    # device = relationship("Device", back_populates="alarm_data")

class HistoricalData(Base):
    """Model untuk data historis per menit iSolarCloud"""
    __tablename__ = 'isolar_historical_data'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    ps_key = Column(String(100), nullable=False, index=True)
    device_sn = Column(String(100), ForeignKey('isolar_devices.device_sn'))
    device_name = Column(String(255))
    timestamp = Column(DateTime, nullable=False, index=True)
    formatted_timestamp = Column(String(50))
    
    # Power measurements
    active_power = Column(Float)
    reactive_power = Column(Float)
    dc_power = Column(Float)
    apparent_power = Column(Float)
    
    # Voltage measurements
    phase_a_voltage = Column(Float)
    phase_b_voltage = Column(Float)
    phase_c_voltage = Column(Float)
    line_ab_voltage = Column(Float)
    line_bc_voltage = Column(Float)
    line_ca_voltage = Column(Float)
    bus_voltage = Column(Float)
    
    # Current measurements
    phase_a_current = Column(Float)
    phase_b_current = Column(Float)
    phase_c_current = Column(Float)
    
    # Temperature measurements
    internal_air_temp = Column(Float)
    module_temp_1 = Column(Float)
    module_temp_2 = Column(Float)
    module_temp_3 = Column(Float)
    module_temp_4 = Column(Float)
    module_temp_5 = Column(Float)
    module_temp_6 = Column(Float)
    
    # Energy measurements
    today_energy = Column(Float)
    total_energy = Column(Float)
    month_energy = Column(Float)
    year_energy = Column(Float)
    
    # MPPT measurements (16 channels)
    mppt_1_voltage = Column(Float)
    mppt_1_current = Column(Float)
    mppt_2_voltage = Column(Float)
    mppt_2_current = Column(Float)
    mppt_3_voltage = Column(Float)
    mppt_3_current = Column(Float)
    mppt_4_voltage = Column(Float)
    mppt_4_current = Column(Float)
    mppt_5_voltage = Column(Float)
    mppt_5_current = Column(Float)
    mppt_6_voltage = Column(Float)
    mppt_6_current = Column(Float)
    mppt_7_voltage = Column(Float)
    mppt_7_current = Column(Float)
    mppt_8_voltage = Column(Float)
    mppt_8_current = Column(Float)
    
    # String measurements (10 channels)
    string_1_current = Column(Float)
    string_2_current = Column(Float)
    string_3_current = Column(Float)
    string_4_current = Column(Float)
    string_5_current = Column(Float)
    string_6_current = Column(Float)
    string_7_current = Column(Float)
    string_8_current = Column(Float)
    string_9_current = Column(Float)
    string_10_current = Column(Float)
    
    # Raw measurements (untuk data yang tidak terstruktur)
    raw_measurements = Column(Text)  # JSON data
    
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships - dinonaktifkan sementara
    # device = relationship("Device", back_populates="historical_data")

class ComprehensiveReport(Base):
    """Model untuk menyimpan report komprehensif iSolarCloud"""
    __tablename__ = 'isolar_comprehensive_reports'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    ps_id = Column(Integer, ForeignKey('isolar_plants.ps_id'))
    report_type = Column(String(50))  # 'executive_summary', 'plant_performance', etc.
    report_data = Column(Text)  # JSON data
    timestamp = Column(DateTime, default=datetime.utcnow)
    
    # Relationships - dinonaktifkan sementara
    # plant = relationship("Plant")

class DeviceRealtimePoint(Base):
    """Tabel ringkas untuk menyimpan real-time point per device (mudah dibaca)."""
    __tablename__ = 'isolar_device_realtime_points'

    id = Column(Integer, primary_key=True, autoincrement=True)
    ps_key = Column(String(100), index=True)
    device_sn = Column(String(100), index=True)
    device_name = Column(String(255))
    device_type_code = Column(Integer, index=True)
    ps_id = Column(Integer, index=True)
    device_time = Column(String(20), index=True)  # format yyyyMMddHHmmss
    dev_status = Column(Integer)
    dev_fault_status = Column(Integer)
    communication_dev_sn = Column(String(100))
    
    # Simpan semua nilai p{point_id} dalam JSON agar fleksibel
    points_json = Column(Text)
    timestamp = Column(DateTime, default=datetime.utcnow)

class PointDictionary(Base):
    """Kamus measuring point per device type (agar mudah dibaca/ditranslate)."""
    __tablename__ = 'isolar_point_dictionary'

    id = Column(Integer, primary_key=True, autoincrement=True)
    device_type_code = Column(Integer, index=True)
    point_id = Column(Integer, index=True)
    point_name = Column(String(255))
    point_unit = Column(String(50))
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

class PowerGenerationReport(Base):
    """Model untuk menyimpan data report power generation per jam seperti yang ditampilkan dalam gambar"""
    __tablename__ = 'isolar_power_generation_reports'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    ps_id = Column(Integer, nullable=False, index=True)
    plant_name = Column(String(255), nullable=False)
    report_date = Column(String(10), nullable=False, index=True)  # Format: YYYY-MM-DD
    report_hour = Column(Integer, nullable=False, index=True)  # 0-23
    timestamp = Column(DateTime, nullable=False, index=True)  # Kombinasi date + hour
    
    # Data sesuai dengan kolom dalam gambar
    installed_power_kwp = Column(Float)  # Installed power (kWp)
    realtime_power_kw = Column(Float)  # Real-time power (kW)
    daily_yield_kwh = Column(Float)  # Daily yield (kWh)
    total_yield_kwh = Column(Float)  # Total yield (kWh)
    daily_equivalent_hours = Column(Float)  # Daily equivalent hours (h)
    daily_consumption_kwh = Column(Float)  # Daily consumption (kWh)
    total_power_consumption_kw = Column(Float)  # Total power consumption (kW)
    
    # Metadata
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Raw data untuk backup
    raw_data = Column(Text)  # JSON data dari API response

class PowerGenerationSummary(Base):
    """Model untuk menyimpan ringkasan data power generation per plant per hari"""
    __tablename__ = 'isolar_power_generation_summary'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    ps_id = Column(Integer, nullable=False, index=True)
    plant_name = Column(String(255), nullable=False)
    report_date = Column(String(10), nullable=False, index=True)  # Format: YYYY-MM-DD
    
    # Ringkasan harian
    total_daily_yield_kwh = Column(Float)  # Total energi harian
    max_realtime_power_kw = Column(Float)  # Daya maksimum dalam sehari
    avg_realtime_power_kw = Column(Float)  # Daya rata-rata dalam sehari
    total_daily_equivalent_hours = Column(Float)  # Total equivalent hours
    total_daily_consumption_kwh = Column(Float)  # Total konsumsi harian
    total_daily_power_consumption_kw = Column(Float)  # Total daya konsumsi harian
    
    # Metadata
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

class DatabaseManager:
    """Manager untuk operasi database MySQL"""
    
    def __init__(self, database_url=None):
        if database_url is None:
            # Gunakan konfigurasi MySQL dari config
            database_url = DatabaseConfig.DATABASE_URL
        
        # Konfigurasi engine dengan pool koneksi untuk MySQL
        self.engine = create_engine(
            database_url,
            poolclass=QueuePool,
            pool_size=DatabaseConfig.POOL_SIZE,
            max_overflow=DatabaseConfig.MAX_OVERFLOW,
            pool_timeout=DatabaseConfig.POOL_TIMEOUT,
            pool_recycle=DatabaseConfig.POOL_RECYCLE,
            echo=False,
            connect_args={
                "charset": "utf8mb4",
                "use_unicode": True,
                "autocommit": False
            }
        )
        self.SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=self.engine)
        
    def create_tables(self):
        """Membuat semua tabel dengan urutan yang benar"""
        try:
            # Buat semua tabel sekaligus dengan Base.metadata.create_all
            # SQLAlchemy akan menangani urutan pembuatan tabel secara otomatis
            Base.metadata.create_all(bind=self.engine)
            # Jalankan migrasi ringan untuk menambah kolom yang belum ada
            try:
                self._migrate_isolar_devices_columns()
            except Exception as _migrate_err:
                # Jangan hentikan proses jika migrasi ringan gagal
                pass
            print("SUCCESS: All MySQL database tables created successfully")
        except Exception as e:
            print(f"ERROR: Error creating MySQL database tables: {str(e)}")
            # Coba buat tabel satu per satu tanpa foreign key constraint
            try:
                print("Trying to create tables without foreign key constraints...")
                self._create_tables_without_fk()
                # Coba migrasi ringan setelah pembuatan tabel manual
                try:
                    self._migrate_isolar_devices_columns()
                except Exception:
                    pass
            except Exception as e2:
                print(f"ERROR: Error creating tables without FK: {str(e2)}")
                raise
    
    def _create_tables_without_fk(self):
        """Membuat tabel tanpa foreign key constraint"""
        from sqlalchemy import MetaData, Table, Column, Integer, String, Float, DateTime, Text
        
        # Buat metadata baru tanpa foreign key
        metadata = MetaData()
        
        # Tabel plants
        plants_table = Table('plants', metadata,
            Column('id', Integer, primary_key=True, autoincrement=True),
            Column('ps_id', Integer, unique=True, nullable=False),
            Column('ps_name', String(255), nullable=False),
            Column('ps_location', String(500)),
            Column('ps_status', String(50)),
            Column('total_capacity_value', Float),
            Column('total_capacity_unit', String(20)),
            Column('total_energy_value', Float),
            Column('total_energy_unit', String(20)),
            Column('today_energy_value', Float),
            Column('today_energy_unit', String(20)),
            Column('curr_power_value', Float),
            Column('curr_power_unit', String(20)),
            Column('today_income_value', Float),
            Column('today_income_unit', String(20)),
            Column('total_income_value', Float),
            Column('total_income_unit', String(20)),
            Column('co2_reduce_value', Float),
            Column('co2_reduce_unit', String(20)),
            Column('fault_count', Integer, default=0),
            Column('alarm_count', Integer, default=0),
            Column('install_date', String(50)),
            Column('created_at', DateTime),
            Column('updated_at', DateTime)
        )
        
        # Tabel devices
        devices_table = Table('devices', metadata,
            Column('id', Integer, primary_key=True, autoincrement=True),
            Column('device_sn', String(100), unique=True, nullable=False),
            Column('device_name', String(255)),
            Column('device_type', String(100)),
            Column('device_model_code', String(100)),
            Column('factory_name', String(255)),
            Column('dev_status', String(50)),
            Column('dev_fault_status', String(50)),
            Column('grid_connection_date', String(50)),
            Column('rel_time', String(50)),
            Column('ps_key', String(100)),
            Column('ps_id', Integer),  # Tanpa foreign key constraint
            Column('created_at', DateTime),
            Column('updated_at', DateTime)
        )
        
        # Buat tabel
        metadata.create_all(bind=self.engine)
        print("SUCCESS: Tables created without foreign key constraints")
    
    def get_session(self):
        """Mendapatkan session database"""
        return self.SessionLocal()

    def _migrate_isolar_devices_columns(self):
        """Menambahkan kolom baru ke tabel isolar_devices jika belum ada (tanpa menghapus data)."""
        from sqlalchemy import inspect
        insp = inspect(self.engine)
        if not insp.has_table('isolar_devices'):
            return
        existing_cols = {col['name'] for col in insp.get_columns('isolar_devices')}

        # Definisikan kolom yang diperlukan: (nama kolom, definisi SQL)
        required_columns = [
            ('chnnl_id', 'INT'),
            ('communication_dev_sn', 'VARCHAR(100)'),
            ('device_code', 'INT'),
            ('device_model_id', 'INT'),
            ('device_type_code', 'INT'),
            ('type_name', 'VARCHAR(100)'),
            ('rel_state', 'INT'),
            ('uuid', 'INT'),
            ('firmware_version_info', 'LONGTEXT'),
            ('raw_data', 'LONGTEXT'),
        ]

        with self.engine.connect() as conn:
            for col_name, col_def in required_columns:
                if col_name not in existing_cols:
                    try:
                        conn.execute(text(f"ALTER TABLE isolar_devices ADD COLUMN {col_name} {col_def}"))
                        conn.commit()
                    except Exception:
                        # Lewati jika gagal (misal hak akses), agar tidak menghentikan proses utama
                        pass
    
    def close_session(self, session):
        """Menutup session database"""
        session.close()
    
    def test_connection(self):
        """Test koneksi database"""
        try:
            session = self.get_session()
            session.execute(text("SELECT 1"))
            session.close()
            print("SUCCESS: MySQL database connection successful")
            return True
        except Exception as e:
            print(f"ERROR: MySQL database connection failed: {str(e)}")
            return False
    
    def create_database_if_not_exists(self):
        """Membuat database jika belum ada"""
        try:
            # Koneksi tanpa database untuk membuat database
            temp_url = DatabaseConfig.DATABASE_URL.rsplit('/', 1)[0] + '/mysql'
            temp_engine = create_engine(temp_url)
            
            with temp_engine.connect() as conn:
                # Set charset untuk MySQL
                conn.execute(text(f"CREATE DATABASE IF NOT EXISTS {DatabaseConfig.DB_NAME} CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci"))
                conn.commit()
                print(f"SUCCESS: Database '{DatabaseConfig.DB_NAME}' created or already exists")
            
            temp_engine.dispose()
            return True
        except Exception as e:
            print(f"ERROR: Error creating database: {str(e)}")
            return False