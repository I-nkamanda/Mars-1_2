import csv #csv. 파일을 읽을 테니까
import os
import pickle #파이썬 객체(메모리 속 객체)를 직렬화 (bytes stream으로 바꿔줌)

# # CSV항목을 comma로 parsing 하는 함수 / Python List 객체로 변환하는 함수
def read_csv_with_split(path="Mars_Base_Inventory_List.csv"): 
    lines = []
    with open(path, encoding = "utf-8") as f:
        for line in f:
            line = line.strip()
            row = line.split(",")
            lines.append(row)
    return lines

def save_bin(path, rows):
    try:
        with open(path, "wb") as f:   # binary write 모드
            pickle.dump(rows, f)
        print(f"BIN 파일 저장 성공: {path}")
    except PermissionError:
        print(f"저장 실패: 권한 오류 ({path})")
    except Exception as e:
        print(f"저장 실패: {e}")

def load_bin(path):
    try:
        with open(path, "rb") as f:   # binary read 모드
            rows = pickle.load(f)
        print(f"BIN 파일 읽기 성공: {path}")
        return rows
    except FileNotFoundError:
        print(f"파일 없음: {path}")
    except Exception as e:
        print(f"읽기 실패: {e}")
        return None

# def parse(row: list):
#     name, wgt, grav, wkn, flm = row
#     return name, wgt, grav, wkn, flm

# # 메인 함수
def main():
    print("화성 기지 물자 보관소 접근이 성공적으로 액세스되었습니다.")
    input("물자 목록을 보시려면 엔터를 눌러주세요.")
    print("물자 목록 액세스 중.")
    print("물자 목록 액세스 중..")
    print("물자 목록 액세스 중...")
    print("물자 목록 액세스 중....")
    print("물자 목록 액세스 중.....")

# 파일 읽어들일 때 예외 처리
    try:
        listo = read_csv_with_split("Mars_Base_Inventory_List.csv")
    except FileNotFoundError as e:
        print(f" 인벤토리 파일을 찾을 수 없습니다: {e.filename}")
        print("시스템을 종료합니다.")
        return
    except UnicodeDecodeError:
        print("인코딩 오류 발생: encoding='utf-8'로 다시 시도해 주세요.")
        print("시스템을 종료합니다.")
        return
    except Exception as e:
        print(f"ERROR: 알 수 없는 오류: {e}")
        print("시스템을 종료합니다.")
        return

## 리스트를 인화성 지수 - 를 기준으로 내림차순 정렬
    print("이제 내림차순 정렬을 진행합니다.")
    input("계속 진행하려면 Enter키를 눌러주세요")
    header, rows = listo[0], listo[1:] # 첫줄은 header로, 다음줄부터는 rows
    sorted_rows = sorted(rows, key=lambda x: float(x[4]), reverse = True) #rows만 sorting
    listorder = [header] + sorted_rows #sorting + header 조립
## 내림차순 정렬 후 출력
    print("내림차순 정렬이 완료되었으므로, 1 줄씩 출력합니다.")
    for row in listorder:
        print(row)

## 인화성 지수 0.7 이상인 항목만 필터링해서 별도 출력    
    print("이제 인화도(Flammability)가 0.7 이상인 물질들만 필터링을 진행합니다.")
    input("계속 진행하려면 Enter키를 눌러주세요")
# 필터링
    order_filtered = [r for r in sorted_rows if float(r[4]) >= 0.7] #필터링. sorted_rows를 재활용한다.
    filtered_result = [header] + order_filtered # 조립
#출력
    print("내림차순 정렬이 완료되었으므로, 1 줄씩 출력합니다.")
    for row in filtered_result:
        print(row)

## 해당 필터링 결과를 Mars_Base_Inventory_Danger.csv 로 저장
    print("위험물(flammability>0.7) 리스트를 .csv 파일로 저장합니다.")
    input("계속 진행하려면 Enter키를 눌러주세요")

    try: # 저장처리
        with open("Mars_Base_Inventory_Danger.csv", "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerows(filtered_result)
            print("저장 성공!")
    except PermissionError: #예외처리 - 권한
        print("저장 실패: 파일이 이미 열려 있거나 쓰기 권한이 없습니다. ({path})")
        return
    except FileNotFoundError: #예외처리 - 경로
        print("저장 실패: 경로를 찾을 수 없습니다.")
        return
    except UnicodeEncodeError as e: #예외처리 - 인코딩
        print(f"인코딩 오류: {e}. 다른 encoding='utf-8-sig' 등을 시도해 보세요.")
        return
    except OSError as e: # 예외처리 - OS 오류
        print(f"OS 오류: {e}")
        return
    except Exception as e: #예외처리 - 기타 오류
        print(f"알 수 없는 오류: {e}")
        return

    print("(보너스) 계속해서 동 파일을 빠르게 로딩하기 위해서 바이너리(.bin) 파일로도 저장합니다.")
    input("계속 진행하려면 Enter키를 눌러주세요")

    save_bin("Mars_Base_Inventory_List.bin", filtered_result)

    print("'Mars_Base_Inventory_List.bin' 으로 저장이 완료되었습니다.")
    print("다시 .bin 파일을 오픈해서 잘 저장이 되었는 지 보겠습니다.")
    input("계속 진행하려면 Enter키를 눌러주세요")
    binnie = load_bin("Mars_Base_Inventory_List.bin")
    for row in binnie:
        print(row)

    print("안전조치를 완료하였습니다.")
    print("프로그램을 종료합니다..")


if __name__ == "__main__":
    print("직접 실행 중!")
    print ("현재 실행 폴더는: ", os.getcwd())
    main()