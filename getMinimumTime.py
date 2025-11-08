import os
import sys

def getMinimumTime(humanTime, robotTime):

    n = len(humanTime)
    if n == 0:
        return 0

    pairs = list(zip(robotTime, humanTime))

    pairs.sort(key=lambda x: x[0])

    prefix = [0] * (n + 1)
    for i in range(n):
        prefix[i+1] = prefix[i] + pairs[i][1]
    totalHuman = prefix[n]

    best = totalHuman  
    i = 0
    while i < n:
        v = pairs[i][0]
        j = i
        while j < n and pairs[j][0] == v:
            j += 1
        sum_humans_with_robot_le_v = prefix[j]
        sum_humans_with_robot_gt_v = totalHuman - sum_humans_with_robot_le_v
        total_time = max(v, sum_humans_with_robot_gt_v)
        if total_time < best:
            best = total_time
        i = j

    return int(best)


if __name__ == '__main__':
    fptr = open(os.environ.get('OUTPUT_PATH', '/dev/stdout'), 'w')

    humanTime_count = int(sys.stdin.readline().strip())
    humanTime = []
    for _ in range(humanTime_count):
        humanTime_item = int(sys.stdin.readline().strip())
        humanTime.append(humanTime_item)

    robotTime_count = int(sys.stdin.readline().strip())
    robotTime = []
    for _ in range(robotTime_count):
        robotTime_item = int(sys.stdin.readline().strip())
        robotTime.append(robotTime_item)

    result = getMinimumTime(humanTime, robotTime)

    fptr.write(str(result) + '\n')
    fptr.close()

