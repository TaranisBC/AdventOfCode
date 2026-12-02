program = "ggrrogvobgovroggbvrbgvogbbbgrbrbrbrbgoorggborbvbgggvrrbvovgboggbbororgrbovgbrrorrobrrobvrvrrgrbbbbrggorbrrggggrgobrvrgrggrorggrrgrrggrrrogorrrrrbobrrobrorvrovggvgobbrgrbogbrvrgobbbbrrgovrrbgrvvgvbggrrrrgbvggogorbrvrrobbrrrgvggogrogbboorrbbrbbbrgrrbrgorborrbvrrbrvbrrborbbrrvrrbbobrvbbgbrovrggogrrgbgvoobrbbrgborbgrvvgrrogrvgbobvvbvbgrgrggrobororooorrogrbgbobrvorgbroobbovrrrrbvrbbbbgrbrrrrogrgboobbbrrborgbboobgroorgorbrggogorvbbrgggvbrbvvbrbvrbbggbggrrrgorrgrooggbobbbovrgborgrbrobrogbbbbrrovggvbrbrovbbrggvrvbvrbbgrovrgggbbvoooggggggbobboorobrbvgrgroovoobrvgrrorgboorovbobbvobrgrobrrrrbgrgrbrbobbbrrovrvoogbvgrorvggogbrgrgvbvgobggrbgrbogrbobobgrggrrrgborggoobbovrgbobbvororbgggrbgbbbbobobborovbrbbbvgrrgobrorbbrboggvbbgbrbogvogorvrvrgovgrggrrvvgrggbgbborbrborbrbggogrbrgbgbvbbgorrrbovbbgogrgrroborborvgbrrgvggbrbgrgbbrrrroggbvobrbrgobgrrgvggrborrrvrgobrrgobvggvbobgbrrbgoogobgvobbrbovobgorrgbbgbbgrrrvbvbgrovgrrbovovgrrgogrvboroorvrbrbrorbgrrbrrobbovgvrrborrgvbbroorggvoggrgbrbggrgbbvggrgrgrbvoogrgrbrvgbvbovbgborrr"
#program = "roygbvroygbvroygbv"

waypoints_order = "roygbvroygbv"

nb_of_each = {
    "r" : program.count("r"),
    "o" : program.count("o"),
    "y" : program.count("y"),
    "g" : program.count("g"),
    "b" : program.count("b"),
    "v" : program.count("v")
}

for key, value in nb_of_each.items():
    print(key, value)

offset = 0
distance = 0
current_waypoint = "r"
index = waypoints_order.index(current_waypoint)
waypoints = waypoints_order[index + 1 : index + 6]
waypoints_checked = []
while len(waypoints_checked) != 6:
    distance += nb_of_each[current_waypoint] * 6 - offset
    waypoints_checked.append(current_waypoint)
    for j in range(5):
        next_waypoint = waypoints[-1 - j]
        if nb_of_each[next_waypoint] > 0:
            offset = j + 1
            current_waypoint = next_waypoint
            index = waypoints_order.index(current_waypoint)
            waypoints = waypoints_order[index + 1: index + 6]
            break
        else:
            waypoints_checked.append(next_waypoint)

print(distance)