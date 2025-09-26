# -*- coding: utf-8 -*-
import json
import os

class SchematicGenerator:
    """
    부품 라이브러리를 기반으로 회로도를 자동으로 생성하는 클래스.
    """
    def __init__(self, library_path):
        """
        생성자. 부품 라이브러리를 불러옵니다.

        Args:
            library_path (str): component_library.json 파일의 경로.
        """
        self.library = self._load_library(library_path)
        self.schematic = {
            "components": [],
            "nets": [] # 부품 간의 연결 정보
        }

    def _load_library(self, library_path):
        """부품 라이브러리 JSON 파일을 불러옵니다."""
        try:
            with open(library_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        except FileNotFoundError:
            print(f"오류: 부품 라이브러리를 찾을 수 없습니다 - {library_path}")
            return []

    def find_component_in_library(self, component_name):
        """라이브러리에서 부품 이름으로 부품 정보를 찾습니다."""
        for component in self.library:
            if component.get('name') == component_name:
                return component
        return None

    def add_component(self, component_name, instance_name):
        """
        회로도에 부품을 추가합니다.

        Args:
            component_name (str): 라이브러리에 정의된 부품 이름 (예: "R1").
            instance_name (str): 회로도에 사용될 고유한 부품 이름 (예: "R_LED").
        """
        component_data = self.find_component_in_library(component_name)
        if component_data:
            # 인스턴스 이름을 부여하여 회로도에 추가
            instance_data = component_data.copy()
            instance_data['instance_name'] = instance_name
            self.schematic["components"].append(instance_data)
            print(f"부품 추가됨: {instance_name} ({component_data.get('type')})")
        else:
            print(f"경고: 라이브러리에서 부품을 찾을 수 없습니다 - {component_name}")

    def save_schematic(self, output_path):
        """생성된 회로도를 JSON 파일로 저장합니다."""
        try:
            with open(output_path, 'w', encoding='utf-8') as f:
                json.dump(self.schematic, f, ensure_ascii=False, indent=4)
            print(f"회로도가 성공적으로 저장되었습니다 - {output_path}")
        except Exception as e:
            print(f"오류: 회로도 저장에 실패했습니다 - {e}")

if __name__ == '__main__':
    # 스크립트가 위치한 디렉토리 경로
    script_dir = os.path.dirname(os.path.realpath(__file__))
    library_file_path = os.path.join(script_dir, 'component_library.json')
    output_file_path = os.path.join(script_dir, 'generated_schematic.json')

    # 1. 생성기 인스턴스 생성 (라이브러리 로드)
    generator = SchematicGenerator(library_path=library_file_path)

    # 2. 회로도에 부품 추가 (예: LED와 저항 회로)
    # 라이브러리에 있는 R1 (10k 저항)을 'R_LED'라는 이름으로 추가
    generator.add_component(component_name="R1", instance_name="R_LED")
    # 라이브러리에 있는 D1 (빨간색 LED)을 'LED1'이라는 이름으로 추가
    generator.add_component(component_name="D1", instance_name="LED1")

    # 3. (향후 구현) 넷(Net) 추가 로직
    # 예: generator.add_net(name="VCC-R1", connections=["VCC", "R_LED.1"])
    # 예: generator.add_net(name="R1-LED1", connections=["R_LED.2", "LED1.A"])
    # 예: generator.add_net(name="LED1-GND", connections=["LED1.K", "GND"])

    # 4. 생성된 회로도를 파일로 저장
    generator.save_schematic(output_path=output_file_path)