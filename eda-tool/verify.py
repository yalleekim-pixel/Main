# -*- coding: utf-8 -*-
import os
import sys
import json

# 스크립트가 다른 모듈(components, schematic_generator 등)을 찾을 수 있도록
# 스크립트의 디렉토리를 파이썬 경로에 추가합니다.
script_dir = os.path.dirname(os.path.realpath(__file__))
sys.path.append(script_dir)

from schematic_generator import SchematicGenerator
from easyeda_parser import load_schematic_data

def run_verification():
    """
    전체 기능 흐름을 검증합니다.
    1. 회로도 생성기를 사용하여 새 회로도를 만듭니다.
    2. 생성된 회로도 파일을 파서로 다시 읽어옵니다.
    3. 읽어온 데이터가 올바른지 확인합니다.
    """
    print("검증을 시작합니다...")

    # 경로 설정
    library_path = os.path.join(script_dir, 'component_library.json')
    output_path = os.path.join(script_dir, 'verification_schematic.json')

    # 1. 회로도 생성
    print("1. 회로도 생성 중...")
    generator = SchematicGenerator(library_path)
    if not generator.library:
        print("검증 실패: 부품 라이브러리를 불러올 수 없습니다.")
        return False

    # 라이브러리에서 MCU와 커패시터를 찾아 회로도에 추가
    generator.add_component(component_name="U2", instance_name="MCU_Core")
    generator.add_component(component_name="C1", instance_name="C_Bypass")
    generator.save_schematic(output_path)

    # 2. 생성된 파일 파싱
    print("\n2. 생성된 회로도 파싱 중...")
    loaded_data = load_schematic_data(output_path)
    if not loaded_data:
        print("검증 실패: 생성된 회로도 파일을 불러올 수 없습니다.")
        return False

    # 3. 데이터 검증
    print("\n3. 데이터 검증 중...")
    components = loaded_data.get("components", [])

    if len(components) != 2:
        print(f"검증 실패: 부품 수가 일치하지 않습니다 (예상: 2, 실제: {len(components)})")
        return False

    component_instances = {c.get('instance_name') for c in components}
    expected_instances = {"MCU_Core", "C_Bypass"}

    if component_instances != expected_instances:
        print(f"검증 실패: 부품 인스턴스 이름이 일치하지 않습니다 (예상: {expected_instances}, 실제: {component_instances})")
        return False

    print("\n검증 성공! 모든 모듈이 의도대로 동작합니다.")
    return True

if __name__ == '__main__':
    if run_verification():
        print("\n최종 검증이 성공적으로 완료되었습니다.")
    else:
        print("\n최종 검증에 실패했습니다.")