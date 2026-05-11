city_info = [('서울', 9765), ('부산', 3441), ('인천', 2964),('광주', 1501), ('대전', 1531)]
length=len(city_info)

sortInfo=sorted(city_info.items(),key=lambda x:x[1])

maxPou=city_info.pop(length-1)
minPou=city_info.pop(0)
sumPou=sum(city_info.items(),key=lambda x:x[1])
avgPou=sumPou/length

print(f"최대 인구도시:{maxPou}")