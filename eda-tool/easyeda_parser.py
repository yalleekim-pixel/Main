# -*- coding: utf-8 -*-
import json

def load_schematic_data(filepath):
    """
    EasyEDA 회로도 파일(JSON)을 불러와 파싱합니다.

    Args:
        filepath (str): 회로도 파일의 경로.

    Returns:
        dict: 파싱된 회로도 데이터.
              파일을 읽지 못하거나 JSON 파싱에 실패하면 None을 반환합니다.
    """
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            data = json.load(f)
        return data
    except FileNotFoundError:
        print(f"오류: 파일을 찾을 수 없습니다 - {filepath}")
        return None
    except json.JSONDecodeError:
        print(f"오류: JSON 파싱에 실패했습니다 - {filepath}")
        return None

if __name__ == '__main__':
    # 이 모듈의 기본 사용법을 보여주는 예제 코드
    # 실제 EasyEDA 파일이 없으므로, 여기서는 개념만 설명합니다.

    # 예시: schematic.json 파일이 있다고 가정
    # schematic_data = load_schematic_data('path/to/your/schematic.json')
    # if schematic_data:
    #     print("회로도 데이터를 성공적으로 불러왔습니다.")
    #     # 여기에 파싱된 데이터를 처리하는 로직 추가
    #     # 예: print(json.dumps(schematic_data, indent=4))

    print("EasyEDA Parser 모듈이 준비되었습니다.")
    print("`load_schematic_data(filepath)` 함수를 사용하여 회로도 파일을 불러올 수 있습니다.")