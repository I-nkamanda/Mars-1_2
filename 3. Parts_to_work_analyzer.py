import numpy as np

def load_csv(path):
    if not path:
        raise ValueError("CSV 파일 경로가 비어 있습니다.")
    try:
        return np.genfromtxt(
            path, 
            delimiter=",",
            dtype=None,
            encoding="utf-8-sig", # -sig는 BOM(Byte-Order Mark)을 제거하기 위한 것.
            names=True
        )
    except OSError as e:
        print(f"[ERROR]파일을 열 수 없습니다: {e}")
        raise

def save_csv(arr, name):
    if arr is None or len(arr) == 0:
        raise ValueError("배열이 비어있네요")
    elif not name:
        raise ValueError("파일 이름을 뭘로 할 지 다시 확인하기!")
    try:
        np.savetxt(name, arr, fmt=["%s", "%.3f"], delimiter=",", header="parts,strength", comments="")
        print(f"[INFO] '{name}' 파일 저장 완료!")
        return
    except OSError as e:
        print(f"[ERROR]파일을 지정한 위치에 'write' 할 수 없었습니다.")
        raise


    


def main():
    print("저장소 1~3의 인벤토리 및 강도 자료를 읽어들이겠습니다.")

    # CSV 파일 3개 읽기
    print("저장소 1 자료 읽어들이는 중....")
    arr1 = load_csv("mars_base_main_parts-001.csv")
    print("저장소 1 자료 읽어들이기 성공!")
    print("저장소 2 자료 읽어들이는 중....")
    arr2 = load_csv("mars_base_main_parts-002.csv")
    print("저장소 2 자료 읽어들이기 성공!")
    print("저장소 3 자료 읽어들이는 중....")
    arr3 = load_csv("mars_base_main_parts-003.csv")
    print("저장소 3 자료 읽어들이기 성공!")

    print("3개의 저장소에서 읽어들인 자료를 취합하는 중....")
    parts = np.concatenate([arr1, arr2, arr3])

    # print (parts)
    part_names = parts['parts'] # parts 배열에서 'parts' 항목 이하 값을 part_names 로 지칭
    strengths = parts['strength'].astype(float) #parts 배열의 'strength' 부분을 자료값 float로 변환 후 strengths로 저장
    print("이제, 평균값을 계산합니다.....")
    unique_parts, inv = np.unique(part_names, return_inverse=True) #np.unique -> part_names 배열을 읽어서 내림차순으로(알파벳) 이름 리스트를 unique_parts, 같은 이름이 있는 횟수를 inv 배열로 저장함. 
    sums = np.bincount(inv, weights = strengths) # 가중치 합을 구하게 됨. 가중치 합이란 같은 이름으로 지정된 항목을 죄다 더한 것
    counts = np.bincount(inv) #parts 내 unique한 항목이 나오는 횟수 (전체 갯수)

    means = sums / counts # 전체 가중치 합을 갯수로 나누니까 평균이 나오게 되는 것임.

    print("평균값 계산 완료...")
    # print(means)
    mask = means <50 # numPy 1D 배열을 50과 비교, 50 미만의 값을 가려내는 "Boolean 마스크"를 만듬.
    print("strength가 50 미만인 값을 계산합니다.. ")
    # print(mask.sum()) # 참고: mask는 True/False 값의 배열로, 모든 원소가 50 미만이면 True를 만들어줌

    names = unique_parts[mask] #배열[마스크] 를 Boolean indexing이라고 함. unique_parts에서 mask가 True(50미만) 인 위치의 이름들만 뽑음.
    vals = means[mask] # 동일 마스크로 means에도 해당 값들만 선택.
    to_save = np.empty((names.size, 2), dtype=object)  #비어있는 2 x names.size 크기의 빈 배열 생성. data type는 names(str)와 vals(숫자)를 한 배열에 담기 위해서 object로 설정
    to_save[:,0] = names #to save의 모든 행(:), 첫번째 열(0)에 names 배열 대입 (이름들을 채워넣음)
    to_save[:,1] = vals # 마찬가지로 모든 행(:), 두번째 열(1)에 vals 대입 (평균 strength값)

  
    save_csv(to_save, "parts_to_work_on.csv") #csv 파일 저장
    # 여기서부터는 보너스 과제

    print("방금 저장한 .csv 파일을 읽어들입니다.")
    parts2 = load_csv("parts_to_work_on.csv") #인쇄한 그대로 읽어들이고
    print(parts2.dtype.names) #
    
    print("읽어들인 행렬을 전치합니다...")
    
    parts2_array = np.column_stack([parts2['parts'], parts2['strength']])
    parts3 = parts2_array.T #바로 .T로 전치행렬(Transpose) 만듬ㄹ기
    
    print("전치된 리스트를 출력합니다. 소숫점은 세 자리까지 제한합니다.")
    np.set_printoptions(precision=3, suppress=True)
    print(parts3)
    np.savetxt("parts_transposed.csv", parts3, fmt="%s", delimiter=",")



if __name__ == "__main__":
    print("직접 실행 중!")
    main()




# print("total")
# print(arr1)
# print("names")
# print(arr1.dtype.names)
# print("shapes")
# print(arr1.shape)
# print("sample")
# print(arr1[:3])
# parts[:5])
#print(parts[1])
#print(parts["parts"][:5])
# print(parts["strength"][:5])
    # print(np.bincount(inv))
    # print(unique_parts[:5])
    # print(inv[:10])
#   save_csv(parts, "3darray.csv")
#    to_save = np.column_stack([unique_parts[mask], means[mask]])
#    print(to_save[:5])
#   print(to_save.dtype)
#     print(to_save[:3])