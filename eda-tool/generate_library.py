# -*- coding: utf-8 -*-
import json
import sys
import os

# Add the script's directory to the Python path to find the 'components' module
# This allows running the script from any directory
sys.path.append(os.path.dirname(os.path.realpath(__file__)))

from components import (
    Resistor, Capacitor, Transistor, FET, IC, LED, Diode,
    Potentiometer, Encoder, MCU, Inductor
)

def create_component_library():
    """
    다양한 전자 부품의 인스턴스를 생성하고 리스트에 담아 반환합니다.
    """
    library = [
        # 저항
        Resistor(name="R1", symbol="RES-US", footprint="R_0805", resistance="10k", tolerance="5%"),
        Resistor(name="R2", symbol="RES-US", footprint="R_0603", resistance="1.2k", tolerance="1%"),

        # 커패시터
        Capacitor(name="C1", symbol="CAP-US", footprint="C_0805", capacitance="100nF", voltage_rating="50V"),
        Capacitor(name="C2", symbol="CAP-POL-US", footprint="CP_Elec_5x5.8", capacitance="10uF", voltage_rating="16V"),

        # 트랜지스터
        Transistor(name="Q1", symbol="NPN-BCE", footprint="TO-92", transistor_type="NPN", max_power="625mW", hfe="100-300"),

        # FET
        FET(name="Q2", symbol="MOSFET-N", footprint="TO-220", fet_type="N-Channel", vgs_th="4V", rds_on="0.085Ohm"),

        # IC
        IC(name="U1", symbol="OPAMP", footprint="DIP-8", pin_count=8, description="General Purpose Op-Amp"),

        # LED
        LED(name="D1", symbol="LED", footprint="LED_0805", color="Red", forward_voltage="2.1V", forward_current="20mA"),

        # 다이오드
        Diode(name="D2", symbol="DIODE", footprint="D_SOD-123", diode_type="Schottky", reverse_voltage="40V", forward_current="1A"),

        # 가변 저항 (볼륨)
        Potentiometer(name="RV1", symbol="POT", footprint="POT_TRIM_3296W", max_resistance="10k", taper="Linear"),

        # 엔코더
        Encoder(name="ENC1", symbol="ENCODER", footprint="ENCODER_EC11", encoder_type="Incremental", resolution="24PPR"),

        # MCU
        MCU(name="U2", symbol="MCU_ATMega328", footprint="TQFP-32", pin_count=32,
            description="8-bit AVR Microcontroller", core="AVR", flash_memory="32KB", ram="2KB"),

        # 인덕터
        Inductor(name="L1", symbol="INDUCTOR", footprint="L_0805", inductance="10uH", max_current="300mA", tolerance="10%"),
    ]

    # 각 부품 객체를 딕셔너리로 변환
    library_dict = [comp.to_dict() for comp in library]
    return library_dict

if __name__ == "__main__":
    component_data = create_component_library()

    # Define the output path relative to the script's location
    output_dir = os.path.dirname(os.path.realpath(__file__))
    output_path = os.path.join(output_dir, 'component_library.json')

    # JSON 파일로 저장
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(component_data, f, ensure_ascii=False, indent=4)

    print(f"{output_path} 파일이 성공적으로 생성되었습니다.")