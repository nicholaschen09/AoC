# day 2

from collections import Counter

# input
waypoints = "vrroyvrorbryvryvrrbrvrvyvvvbrrorrrrrrybbvbbbrvrvbryoryvobbbyorbvbrborrvvyvyobroyvbyyovyyvybryvorrbvbryyyrryrvvbyyvvyyyrrrvrbboryyrrovryvoyroovvvvbovrrvbbrrvyvbvvyrobrvvvrybbryvrrvrvrrvrbbyrrvvvrorybyrryrrbrrbvvyybrybbryyvvvyrrboryyyrvorovybbbyvyrbyvbbrbbbbobryyrvrvvobvvvoryybvybrbrvbyryovvvbvvoobbrbyrryrbrrrvybvrrrorbryrbvbvbbbyvyvyrbbbbryboboobrrbovyvvborvrvyyvryrvrrrbvryybvbvyrboyyvrovyobyobroryboboyvyroybrybbbryybrrrvvyyooyorrrbvvrroyryrvbbbrbbbyybrbybybybborvbrbbybrrrbboyyybbrvryyvovoyroobyrbbobrovovrvyrybobryvvbrbvyrbbbrvryvovrrvrybbvbvvvrrbbrvbrvvrbybryyyoovryobybvybbbrybvvorrrrbyyyvbvorrbrrrryrvobyrrbbybbrvbvvyyoovybyyyryyovrrrrbvbyorbbbbvrryvyoboybbbvvorbbbbvoybbrroryorrvvryyyybyoyyybyoyorvvyorrrrbryvybyrbvvrrrbrrrrryvybvbbvrbybborroyborbvrboyryyrovbbbbvbrvoyvvrybrrrrbvrvvbvyyvbvbvyyrbvvrvrrbrybvrrybbbovvobrrrvvryvbrbrorryrrobrybbrrvrryrybyyorbvovbooryvrbybrroyvovobvbyvbryryvvrvrrrrborbbborbyrbryorbrorbrybrbbrvyryyvroyvbvyrvbroyrrvrvyyyrovoobbrrorvbyrrryryboyyoovrbobbobvr"

# part 2: rearrange waypoints to give largest distance

# look at all the chars in the original string, count each for each colour mappuing and then reorder in the order
# r, v, b, g, y, o

far_waypoints = ""

# makes a mapping of all the counts per colour in waypoints
letter_counts = Counter(waypoints)

# this loops through each letter in that string
for letter in "rvgbyo":
    # you can get the count using the letter index and multiply with the letter and add to string
    far_waypoints += letter * letter_counts[letter]


# every fixed path looks like this: roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv...
# so for every waypoint, you must skip an entire roygbv and start at the next 
# another way would be to just mod it 
# you can just calc dist from using a map of each point to a distance and comparing it the curr waypoint

# mapping for colours and positions
colors = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}

distance = 0
pos = 0

for ch in far_waypoints.strip():
    # sets the mapping at the curr colour
    target = colors[ch]
    # in python, you can do this so that if the answer for left is 0, it becomes 0 or 6 and it falls back to 6
    dist = (target - pos) % 6 or 6
    distance += dist
    pos = target

print(distance)

