import math

def sphere_area(diameter, material, thickness = 1):
    
    glass, aluminum, carbon_steel = 2.4, 2.7, 7.85
    rad = diameter / 2
    rad_cm = rad*100
    thick_m = thickness / 100
    marsgrav = 0.38

    if material == "glass":
        density = glass
    elif material == "aluminum":
        density = aluminum
    elif material == "carbon_steel":
        density = carbon_steel
    else:
        print ("Wrong material! Check again")
        return
    
    area = 3 * math.pi * rad ** 2 + math.pi * (rad - thick_m) ** 2 # 반구 겉부분 표면적(rad) + 반구 안쪽 표면적(rad - thick_m) + 바닥면적 (고리)

    mars_weight = marsgrav * density * 1000 * 2 / 3 * math.pi * ((rad)**3 - (rad - thick_m)**3) # 화성중력 * 밀도 * 2/3π (겉치수^3 - 안치수^3)

    return area, mars_weight
    
    print("Hello World!")


def main():
    print("현재 존재하는 재료들로 돔 구조물을 만들 떄 특성 계산기입니다.")
    print("그러면, 시작해보도록 하죠.")

    while True:
        inp1 = input("돔의 바닥 지름을 입력해 주세요 (단위: m): ")
 #1번째 입력 예외조항 확인
        print("돔 바닥 지름값 입력 유효성 검증 중...")
        try:
                dia = float(inp1)
                print("유효한 바닥 지름 값입니다.")
        except ValueError as e:
            print(f"수치 값이 잘못 입력되었습니다: {e}")
            print("처음부터 다시 입력합니다.")
            continue
        inp2 = input("재질을 입력해 주세요(glass, aluminum, carbon_steel 중 택일): ")
# 2번째 입력 예외조항 확인 
        print("돔 재질 입력 유효성 검증 중...")
        if inp2 == "glass":
            mat = "glass"
        elif inp2 == "aluminum":
            mat = "aluminum"
        elif inp2 == "carbon_steel":
            mat = "carbon_steel"
        else:
            print(f"잘못된 재질이 입력되었습니다. 'glass, aluminum, carbon_steel' 중 하나를 입력해주세요.")
            print("처음부터 다시 시작해주세요.")
            continue
        inp3 = input("돔의 두께를 입력해 주세요(cm 단위, 기본값 1cm): ")
# 3 번째 예외조항 확인
        if not inp3:
            print("돔의 두께는 기본값인 1cm으로 설정됩니다...")
            thi = 1
        else:
            try:
                thi = float(inp3)
            except ValueError as e:
                print(f"수치 값이 잘못 입력되었습니다: {e}")
                print("처음부터 다시 시작해주세요.")
                continue

        print("계산 중....")
        area, weight = sphere_area(dia, mat, thi)
        print("계산 결과를 표시합니다:")
        print(f"재질 => {mat}, 지름 => {dia}m, 두께 => {thi}cm, 면적 => {area:.3f}m^2, 무게 => {weight:.3f}kg")

        end = input("계산 프로그램을 종료하려면 'q'를 눌러주세요: ") 
        if end == "q":
            print("계산을 종료합니다. 수고하셨습니다.")
            return
        else:
            print("다음 계산을 진행합니다...")
            continue


if __name__ == "__main__":
    print("직접 실행 중!")
    main()