priority_packages=[['P-2', 56, 99, 81, 53],['P-3',42,101,51,17], ['P-6', 91, 56, 84, 47], ['P-9', 73, 71, 88, 50], ['P-10', 88, 70, 85, 81], ['P-20', 88, 106, 56, 71], ['P-36', 86, 80, 78, 146], ['P-41', 104, 90, 68, 72], ['P-45', 91, 72, 81, 92], ['P-46', 71, 62, 94, 39], ['P-50', 73, 104, 64, 75], ['P-68', 92, 46, 81, 62], ['P-73', 104, 86, 63, 79], ['P-82', 66, 71, 97, 130], ['P-94', 67, 98, 66, 95], ['P-103', 44, 78, 102, 84], ['P-105', 80, 95, 103, 225], ['P-106', 90, 54, 92, 100], ['P-124', 54, 104, 72, 96], ['P-125', 68, 85, 91, 139], ['P-129', 110, 59, 85, 64], ['P-133', 63, 109, 91, 174], ['P-134', 80, 88, 97, 150], ['P-139', 96, 84, 75, 123], ['P-142', 92, 74, 83, 169], ['P-145', 75, 106, 79, 66], ['P-157', 88, 88, 54, 30], ['P-165', 103, 96, 93, 267], ['P-168', 68, 87, 88, 109], ['P-183', 105, 72, 57, 37], ['P-187', 54, 84, 78, 97], ['P-211', 96, 95, 81, 142], ['P-212', 105, 74, 48, 96], ['P-215', 87, 89, 80, 126], ['P-217', 78, 74, 72, 97], ['P-219', 94, 61, 76, 57], ['P-224', 68, 99, 56, 103], ['P-238', 50, 69, 102, 74], ['P-252', 48, 110, 95, 139], ['P-255', 64, 98, 96, 78], ['P-264', 60, 68, 108, 35], ['P-273', 85, 79, 71, 127], ['P-274', 75, 88, 110, 114], ['P-277', 54, 108, 105, 93], ['P-282', 107, 92, 54, 147], ['P-283', 100, 97, 66, 79], ['P-284', 70, 110, 52, 86], ['P-285', 81, 108, 54, 78], ['P-295', 49, 109, 69, 32], ['P-297', 103, 101, 68, 149], ['P-299', 83, 87, 80, 55], ['P-300', 97, 69, 101, 57], ['P-319', 48, 102, 101, 144], ['P-329', 94, 65, 58, 26], ['P-333', 100, 85, 72, 59], ['P-350', 85, 60, 69, 52], ['P-356', 77, 99, 95, 133], ['P-365', 88, 110, 95, 217], ['P-366', 56, 71, 105, 112], ['P-376', 101, 101, 89, 73], ['P-377', 101, 88, 105, 118], ['P-394', 109, 90, 81, 68]]
containers=[["ULD-2", 224, 318, 162, 2500],
    ["ULD-3", 244, 318, 244, 2800],
    ["ULD-4", 244, 318, 244, 2800]]

l=[]
for element in priority_packages:
    l.append(element[0])

packages_container_one=l.copy()
packages_container_two=l.copy()
packages_container_three=l.copy()

volume_container_one=containers[0][1]*containers[0][2]*containers[0][3]
volume_container_two=containers[1][1]*containers[1][2]*containers[1][3]
volume_container_three=containers[2][1]*containers[2][2]*containers[2][3]

weight_container_one=containers[0][-1]
weight_container_two=containers[1][-1]
weight_container_three=containers[2][-1]

v=0
w=0
for element in priority_packages:
    v+=element[1]*element[2]*element[3]
    w+=element[-1]

volume_packages_container_one=v
volume_packages_container_two=v
volume_packages_container_three=v

weight_packages_container_one=w
weight_packages_container_two=w
weight_packages_container_three=w


packages_volume=[]
l1=[]
for element in priority_packages:
    ans=[]
    ans.append(element[1]*element[2]*element[3])
    ans.append(element[0])
    l1.append(ans)
l1.sort()
l1.reverse()
for element in l1:
    packages_volume.append(element)
    packages_volume.append(element)
packages_volume.extend(l1)

packages_weight=[]
l2=[]
for element in priority_packages:
    ans=[]
    ans.append(element[2])
    ans.append(element[0])
    l2.append(ans)
l2.sort()
l2.reverse()
for element in l2:
    packages_weight.append(element)
    packages_weight.append(element)
packages_weight.extend(l2)



while((volume_container_one/volume_packages_container_one)<1 or (volume_container_two/volume_packages_container_two)<1 or (volume_container_three/volume_packages_container_three)<1 or (weight_container_one/weight_packages_container_one)<1 or (weight_container_two/weight_packages_container_two)<1 or (weight_container_three/weight_packages_container_three)<1):
    a=volume_container_one/volume_packages_container_one
    b=weight_container_one/weight_packages_container_one
    c=volume_container_two/volume_packages_container_two
    d=weight_container_two/weight_packages_container_two
    e=volume_container_three/volume_packages_container_three
    f=weight_container_three/weight_packages_container_three
    minimum=min(a,b,c,d,e,f)
    # print(minimum)
    # if(minimum==a):
    #     print("a")
    # elif(minimum==b):
    #     print("b")
    # elif(minimum==c):
    #     print("c")
    # elif(minimum==d):
    #     print("d")
    # elif(minimum==e):
    #     print("e")
    # elif(minimum==f):
    #     print("f")

    if(minimum==a):
        i=0
        a=packages_volume[i]
        while(a[-1] not in packages_container_one):
            a=packages_volume[i]
            i+=1
        packages_volume.remove(a)
        for element in packages_weight:
            if element[-1]==a[-1]:
                b=element
                packages_weight.remove(element)
                break
        packages_container_one.remove(a[-1])
        volume_packages_container_one-=a[0]
        weight_packages_container_one-=b[0]

    elif(minimum==b):
        i=0
        a=packages_weight[i]
        while(a[-1] not in packages_container_one):
            a=packages_weight[i]
            i+=1
        packages_weight.remove(a)
        for element in packages_volume:
            if element[-1]==a[-1]:
                b=element
                packages_volume.remove(element)
                break
        packages_container_one.remove(a[-1])
        weight_packages_container_one-=a[0]
        volume_packages_container_one-=b[0]
        
    elif(minimum==c):
        i=0
        a=packages_volume[i]
        while(a[-1] not in packages_container_two):
            a=packages_volume[i]
            i+=1
        packages_volume.remove(a)
        for element in packages_weight:
            if element[-1]==a[-1]:
                b=element
                packages_weight.remove(element)
                break
        packages_container_two.remove(a[-1])
        volume_packages_container_two-=a[0]
        weight_packages_container_two-=b[0]

    elif(minimum==d):
        i=0
        a=packages_weight[i]
        while(a[-1] not in packages_container_two):
            a=packages_weight[i]
            i+=1
        packages_weight.remove(a)
        for element in packages_volume:
            if element[-1]==a[-1]:
                b=element
                packages_volume.remove(element)
                break
        packages_container_two.remove(a[-1])
        weight_packages_container_two-=a[0]
        volume_packages_container_two-=b[0]
    elif(minimum==e):
        i=0
        a=packages_volume[i]
        while(a[-1] not in packages_container_three):
            a=packages_volume[i]
            i+=1
        packages_volume.remove(a)
        for element in packages_weight:
            if element[-1]==a[-1]:
                b=element
                packages_weight.remove(element)
                break
        packages_container_three.remove(a[-1])
        volume_packages_container_three-=a[0]
        weight_packages_container_three-=b[0]
    elif(minimum==f):
        i=0
        a=packages_weight[i]
        while(a[-1] not in packages_container_three):
            a=packages_weight[i]
            i+=1
        packages_weight.remove(a)
        for element in packages_volume:
            if element[-1]==a[-1]:
                b=element
                packages_volume.remove(element)
                break
        packages_container_three.remove(a[-1])
        weight_packages_container_three-=a[0]
        volume_packages_container_three-=b[0]
print("packages_container_one",packages_container_one)
print("packages_container_two",packages_container_two)
print("packages_container_three",packages_container_three)

print("length of priority packages",len(priority_packages))
print("length of packages_container_one",len(packages_container_one))
print("length of packages_container_two",len(packages_container_two))
print("length of packages_container_three",len(packages_container_three))

# final=[]
# for element in packages_container_one:
#     if element not in final:
#         final.append(element)
# for element in packages_container_two:
#     if element not in final:
#         final.append(element)
# for element in packages_container_three:
#     if element not in final:
#         final.append(element)

# ans=[]
# for element in final:
#     if element not in l:
#         ans.append(element)
# print(ans)

# unique=[]
# common=[]
# for element in packages_container_one:
#     if element not in unique:
#         unique.append(element)
#     else:
#         common.append(element)
# for element in packages_container_two:
#     if element not in unique:
#         unique.append(element)
#     else:
#         common.append(element)
# for element in packages_container_three:
#     if element not in unique:
#         unique.append(element)
#     else:
#         common.append(element)
# print("common",common)
# # print(packages_volume)
# # print(packages_weight)

# print(len(priority_packages))