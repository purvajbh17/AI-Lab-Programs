def vacuum_agent(location, rooms):
    if rooms[location] == 'Dirty':
        return 'Suck'
    return 'Right' if location == 'A' else 'Left'

rooms = {'A': 'Dirty', 'B': 'Dirty'}
location = 'A'
print('Initial:', rooms)
while 'Dirty' in rooms.values():
    action = vacuum_agent(location, rooms)
    print(location, action)
    if action == 'Suck':
        rooms[location] = 'Clean'
    else:
        location = 'B' if action == 'Right' else 'A'
print('Final:', rooms)
