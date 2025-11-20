# Task: To decrease the cost nk where n is the number of ulds over which the priority packages are spread.
# And to decrease the left over space and left over weight after placing priority packages in the assigned ulds.
# Following is the list of all uld's where first element is the uld number, second is its length, third is its width, fourth is its height and fifth is its weight limit
uld = [
    ["ULD-1", 224, 318, 162, 2500],
    ["ULD-2", 224, 318, 162, 2500],
    ["ULD-3", 244, 318, 244, 2800],
    ["ULD-4", 244, 318, 244, 2800],
    ["ULD-5", 244, 318, 285, 3500],
    ["ULD-6", 244, 318, 285, 3500]
]

volume_uld_sorted_decreasing_order=[]
for i in range(len(uld)):
    vol=uld[i][1]*uld[i][2]*uld[i][3]
    ans=(vol,i+1)
    volume_uld_sorted_decreasing_order.append(ans)
volume_uld_sorted_decreasing_order.sort()
volume_uld_sorted_decreasing_order.reverse()

weight_limit_uld_sorted_decreasing_order=[]
for m in range(len(uld)):
    ans=(uld[m][4],m+1)
    weight_limit_uld_sorted_decreasing_order.append(ans)
weight_limit_uld_sorted_decreasing_order.sort()
weight_limit_uld_sorted_decreasing_order.reverse()

# print("volume_uld_sorted_decreasing_order",volume_uld_sorted_decreasing_order)
# print("weight_limit_uld_sorted_decreasing_order",weight_limit_uld_sorted_decreasing_order)

# Following is the list of priority packages where first element is package number and second is its length, third is its width, fourth is its height and fifth is its weight.
priority_packages=[
["P-2", 56, 99, 81, 53],
["P-3", 42, 101, 51, 17],
["P-6", 91, 56, 84, 47],
["P-9", 73, 71, 88, 50],
["P-10", 88, 70, 85, 81],
["P-15", 84, 49, 60, 57],
["P-16", 48, 93, 63, 82],
["P-17", 83, 63, 57, 29],
["P-20", 88, 106, 56, 71],
["P-23", 51, 50, 110, 59],
["P-36", 86, 80, 78, 146],
["P-41", 104, 90, 68, 72],
["P-42", 62, 109, 41, 46],
["P-45", 91, 72, 81, 92],
["P-46", 71, 62, 94, 39],
["P-49", 69, 40, 100, 55],
["P-50", 73, 104, 64, 75],
["P-68", 92, 46, 81, 62],
["P-69", 84, 47, 54, 57],
["P-71", 99, 43, 60, 41],
["P-73", 104, 86, 63, 79],
["P-82", 66, 71, 97, 130],
["P-86", 65, 63, 41, 50],
["P-94", 67, 98, 66, 95],
["P-103", 44, 78, 102, 84],
["P-105", 80, 95, 103, 225],
["P-106", 90, 54, 92, 100],
["P-109", 98, 79, 44, 53],
["P-112", 63, 79, 67, 20],
["P-117", 52, 49, 65, 33],
["P-124", 54, 104, 72, 96],
["P-125", 68, 85, 91, 139],
["P-126", 85, 64, 60, 94],
["P-129", 110, 59, 85, 64],
["P-133", 63, 109, 91, 174],
["P-134", 80, 88, 97, 150],
["P-136", 47, 66, 102, 36],
["P-139", 96, 84, 75, 123],
["P-142", 92, 74, 83, 169],
["P-145", 75, 106, 79, 66],
["P-147", 65, 46, 55, 36],
["P-148", 67, 100, 49, 50],
["P-150", 54, 42, 58, 12],
["P-157", 88, 88, 54, 30],
["P-162", 46, 104, 65, 36],
["P-163", 49, 83, 83, 45],
["P-165", 103, 96, 93, 267],
["P-168", 68, 87, 88, 109],
["P-180", 80, 71, 59, 43],
["P-181", 98, 58, 57, 93],
["P-183", 105, 72, 57, 37],
["P-187", 54, 84, 78, 97],
["P-188", 86, 51, 51, 12],
["P-199", 58, 67, 73, 59],
["P-207", 70, 45, 95, 46],
["P-211", 96, 95, 81, 142],
["P-212", 105, 74, 48, 96],
["P-214", 58, 81, 61, 40],
["P-215", 87, 89, 80, 126],
["P-216", 44, 64, 83, 57],
["P-217", 78, 74, 72, 97],
["P-219", 94, 61, 76, 57],
["P-222", 88, 73, 41, 59],
["P-224", 68, 99, 56, 103],
["P-226", 60, 72, 74, 27],
["P-232", 67, 84, 47, 38],
["P-236", 91, 56, 56, 57],
["P-238", 50, 69, 102, 74],
["P-252", 48, 110, 95, 139],
["P-255", 64, 98, 96, 78],
["P-264", 60, 68, 108, 35],
["P-265", 47, 60, 58, 37],
["P-266", 61, 88, 53, 37],
["P-270", 52, 70, 47, 12],
["P-273", 85, 79, 71, 127],
["P-274", 75, 88, 110, 114],
["P-275", 74, 77, 45, 31],
["P-277", 54, 108, 105, 93],
["P-280", 90, 61, 53, 75],
["P-282", 107, 92, 54, 147],
["P-283", 100, 97, 66, 79],
["P-284", 70, 110, 52, 86],
["P-285", 81, 108, 54, 78],
["P-295", 49, 109, 69, 32],
["P-297", 103, 101, 68, 149],
["P-299", 83, 87, 80, 55],
["P-300", 97, 69, 101, 57],
["P-304", 51, 68, 89, 31],
["P-310", 65, 59, 43, 15],
["P-319", 48, 102, 101, 144],
["P-320", 64, 53, 57, 55],
["P-329", 94, 65, 58, 26],
["P-333", 100, 85, 72, 59],
["P-350", 85, 60, 69, 52],
["P-352", 89, 43, 66, 32],
["P-353", 66, 61, 70, 33],
["P-356", 77, 99, 95, 133],
["P-360", 80, 76, 53, 23],
["P-365", 88, 110, 95, 217],
["P-366", 56, 71, 105, 112],
["P-375", 48, 67, 97, 35],
["P-376", 101, 101, 89, 73],
["P-377", 101, 88, 105, 118],
["P-380", 41, 56, 62, 22],
["P-394", 109, 90, 81, 68]
]

print("length of priority packages",len(priority_packages))
total_volume_priority_packages=0
for i in range(len(priority_packages)):
    volume=priority_packages[i][1]*priority_packages[i][2]*priority_packages[i][3]
    total_volume_priority_packages+=volume

total_weight_priority_packages=0
for j in range(len(priority_packages)):
    weight=priority_packages[j][4]
    total_weight_priority_packages+=weight

print("total_volume_priority_packages",total_volume_priority_packages)
print("total_weight_priority_packages",total_weight_priority_packages)

min_uld_volume=0
min_uld_weight=0
i=0
j=0
while(min_uld_volume <= total_volume_priority_packages):
    min_uld_volume+= volume_uld_sorted_decreasing_order[i][0]
    i+=1
while(min_uld_weight <= total_weight_priority_packages):
    min_uld_weight+=weight_limit_uld_sorted_decreasing_order[j][0]
    j+=1

minimum_ulds_for_priority_packages= max(i,j)

print("i:",i,"j:",j)
print("minimum_ulds_for_priority_packages",minimum_ulds_for_priority_packages)

# i is minimum number of ULD's as per total_volume_priority_packages
# j is minimum number of ULD's as per total_weight_priority_packages

# Now let's make two lists of ulds, where first list will be based on volume of ulds such that any x number of ulds you pick from the list, their total volume will be bigger than total_volume_priority_packages (x is minimum_ulds_for_priority_packages)
# The second list will be based on weigth limit of ulds such that any x number of ulds you pick from the list, their total weight_limit will always be bigger than total_weight_priority_packages.


v_duplicate=list(volume_uld_sorted_decreasing_order)
w_duplicate=list(weight_limit_uld_sorted_decreasing_order)

v=0
while(v<=total_volume_priority_packages):
    v=0
    for i in range(len(v_duplicate)-1,len(v_duplicate)-minimum_ulds_for_priority_packages-1,-1):
        v=v+v_duplicate[i][0]
    x=v_duplicate.pop()
v_duplicate.append(x)

# print("volume_uld_sorted_decreasing_order",volume_uld_sorted_decreasing_order)
print("v_duplicate",v_duplicate)
# print("v",v)
# print("total_volume_priority_packages",total_volume_priority_packages)
w=0
while(w<=total_weight_priority_packages):
    w=0
    for i in range(len(w_duplicate)-1,len(w_duplicate)-minimum_ulds_for_priority_packages-1,-1):
        w=w+w_duplicate[i][0]
    y=w_duplicate.pop()
w_duplicate.append(y)

# print("weight_limit_uld_sorted_decreasing_order",weight_limit_uld_sorted_decreasing_order)
print("w_duplicate",w_duplicate)
# print("w",w)
# print("total_weight_priority_packages",total_weight_priority_packages)


v_uld=[]
w_uld=[]
for i in range(len(v_duplicate)):
    v_uld.append(v_duplicate[i][1])
for j in range(len(w_duplicate)):
    w_uld.append(w_duplicate[j][1])
ulds_assigned_for_priority_packages=[]
l=[]
while (len(v_uld)!=0 and len(w_uld)!=0 and len(ulds_assigned_for_priority_packages)!=minimum_ulds_for_priority_packages):
    x=v_uld.pop()
    if x in l:
        ulds_assigned_for_priority_packages.append(x)
    else:
        l.append(x)
    y=w_uld.pop()
    if y in l:
        ulds_assigned_for_priority_packages.append(y)
    else:
        l.append(y)



print("ulds_assigned_for_priority_packages",ulds_assigned_for_priority_packages)
