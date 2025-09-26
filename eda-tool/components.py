# -*- coding: utf-8 -*-

class Component:
    """
    모든 전자 부품의 기본이 되는 클래스.
    공통 속성으로 이름, 회로도 심볼, PCB 풋프린트를 가집니다.
    """
    def __init__(self, name, symbol, footprint):
        self.name = name
        self.symbol = symbol
        self.footprint = footprint

    def to_dict(self):
        """부품 정보를 딕셔너리 형태로 반환합니다."""
        return {
            'name': self.name,
            'symbol': self.symbol,
            'footprint': self.footprint,
            'type': self.__class__.__name__
        }


class Resistor(Component):
    """
    저항 부품을 나타내는 클래스.
    고유 속성으로 저항값(resistance)과 허용 오차(tolerance)를 가집니다.
    """
    def __init__(self, name, symbol, footprint, resistance, tolerance):
        super().__init__(name, symbol, footprint)
        self.resistance = resistance  # 저항값 (단위: 옴)
        self.tolerance = tolerance    # 허용 오차 (단위: %)

    def to_dict(self):
        """저항 정보를 딕셔너리 형태로 반환합니다."""
        data = super().to_dict()
        data.update({
            'resistance': self.resistance,
            'tolerance': self.tolerance
        })
        return data


class Capacitor(Component):
    """
    커패시터 부품을 나타내는 클래스.
    고유 속성으로 정전 용량(capacitance)과 내전압(voltage_rating)을 가집니다.
    """
    def __init__(self, name, symbol, footprint, capacitance, voltage_rating):
        super().__init__(name, symbol, footprint)
        self.capacitance = capacitance      # 정전 용량 (단위: 패럿)
        self.voltage_rating = voltage_rating # 내전압 (단위: 볼트)

    def to_dict(self):
        """커패시터 정보를 딕셔너리 형태로 반환합니다."""
        data = super().to_dict()
        data.update({
            'capacitance': self.capacitance,
            'voltage_rating': self.voltage_rating
        })
        return data

class Transistor(Component):
    """
    트랜지스터 부품을 나타내는 클래스.
    BJT (Bipolar Junction Transistor)를 기준으로 합니다.
    """
    def __init__(self, name, symbol, footprint, transistor_type, max_power, hfe):
        super().__init__(name, symbol, footprint)
        self.transistor_type = transistor_type  # 예: "NPN", "PNP"
        self.max_power = max_power          # 최대 전력 소모 (단위: 와트)
        self.hfe = hfe                      # 전류 이득

    def to_dict(self):
        data = super().to_dict()
        data.update({
            'transistor_type': self.transistor_type,
            'max_power': self.max_power,
            'hfe': self.hfe
        })
        return data


class FET(Component):
    """
    FET (Field-Effect Transistor) 부품을 나타내는 클래스.
    """
    def __init__(self, name, symbol, footprint, fet_type, vgs_th, rds_on):
        super().__init__(name, symbol, footprint)
        self.fet_type = fet_type      # 예: "N-Channel", "P-Channel"
        self.vgs_th = vgs_th          # 게이트-소스 스레스홀드 전압 (단위: 볼트)
        self.rds_on = rds_on          # 드레인-소스 ON 저항 (단위: 옴)

    def to_dict(self):
        data = super().to_dict()
        data.update({
            'fet_type': self.fet_type,
            'vgs_th': self.vgs_th,
            'rds_on': self.rds_on
        })
        return data


class IC(Component):
    """
    IC (Integrated Circuit) 부품을 나타내는 클래스.
    """
    def __init__(self, name, symbol, footprint, pin_count, description):
        super().__init__(name, symbol, footprint)
        self.pin_count = pin_count
        self.description = description # IC의 기능 설명

    def to_dict(self):
        data = super().to_dict()
        data.update({
            'pin_count': self.pin_count,
            'description': self.description
        })
        return data


class LED(Component):
    """
    LED (Light Emitting Diode) 부품을 나타내는 클래스.
    """
    def __init__(self, name, symbol, footprint, color, forward_voltage, forward_current):
        super().__init__(name, symbol, footprint)
        self.color = color                      # LED 색상 (예: "Red", "Green")
        self.forward_voltage = forward_voltage  # 순방향 전압 (단위: 볼트)
        self.forward_current = forward_current  # 순방향 전류 (단위: 암페어)

    def to_dict(self):
        data = super().to_dict()
        data.update({
            'color': self.color,
            'forward_voltage': self.forward_voltage,
            'forward_current': self.forward_current
        })
        return data


class Diode(Component):
    """
    다이오드 부품을 나타내는 클래스.
    """
    def __init__(self, name, symbol, footprint, diode_type, reverse_voltage, forward_current):
        super().__init__(name, symbol, footprint)
        self.diode_type = diode_type                # 예: "Standard", "Schottky", "Zener"
        self.reverse_voltage = reverse_voltage      # 최대 역방향 전압 (단위: 볼트)
        self.forward_current = forward_current      # 최대 순방향 전류 (단위: 암페어)

    def to_dict(self):
        data = super().to_dict()
        data.update({
            'diode_type': self.diode_type,
            'reverse_voltage': self.reverse_voltage,
            'forward_current': self.forward_current
        })
        return data


class Potentiometer(Component):
    """
    가변 저항 (Potentiometer/Volume) 부품을 나타내는 클래스.
    """
    def __init__(self, name, symbol, footprint, max_resistance, taper):
        super().__init__(name, symbol, footprint)
        self.max_resistance = max_resistance # 최대 저항값 (단위: 옴)
        self.taper = taper                   # 저항 변화 특성 (예: "Linear", "Logarithmic")

    def to_dict(self):
        data = super().to_dict()
        data.update({
            'max_resistance': self.max_resistance,
            'taper': self.taper
        })
        return data


class Encoder(Component):
    """
    엔코더 부품을 나타내는 클래스.
    """
    def __init__(self, name, symbol, footprint, encoder_type, resolution):
        super().__init__(name, symbol, footprint)
        self.encoder_type = encoder_type # 예: "Incremental", "Absolute"
        self.resolution = resolution     # 분해능 (예: 24 PPR)

    def to_dict(self):
        data = super().to_dict()
        data.update({
            'encoder_type': self.encoder_type,
            'resolution': self.resolution
        })
        return data


class MCU(IC):
    """
    MCU (Microcontroller Unit) 부품을 나타내는 클래스.
    IC 클래스를 상속받아 MCU 관련 속성을 추가합니다.
    """
    def __init__(self, name, symbol, footprint, pin_count, description, core, flash_memory, ram):
        super().__init__(name, symbol, footprint, pin_count, description)
        self.core = core                # CPU 코어 (예: "ARM Cortex-M4")
        self.flash_memory = flash_memory  # 플래시 메모리 크기 (예: "512KB")
        self.ram = ram                  # RAM 크기 (예: "128KB")

    def to_dict(self):
        data = super().to_dict()
        data.update({
            'core': self.core,
            'flash_memory': self.flash_memory,
            'ram': self.ram
        })
        return data


class Inductor(Component):
    """
    인덕터 부품을 나타내는 클래스.
    """
    def __init__(self, name, symbol, footprint, inductance, max_current, tolerance):
        super().__init__(name, symbol, footprint)
        self.inductance = inductance      # 인덕턴스 (단위: 헨리)
        self.max_current = max_current    # 최대 허용 전류 (단위: 암페어)
        self.tolerance = tolerance        # 허용 오차 (단위: %)

    def to_dict(self):
        data = super().to_dict()
        data.update({
            'inductance': self.inductance,
            'max_current': self.max_current,
            'tolerance': self.tolerance
        })
        return data