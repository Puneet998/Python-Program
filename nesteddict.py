course={
    'php':{'duration':'2 months','fees':'15000'},
    'python':{'duration':'2 months','fees':'15000'},
    'java':{'duration':'2 months','fees':'15000'},
}
print(course)
print(course['php'])
print(course.get('php'))
print(course.values())
print(course.items())
course.update({"name":"puneet"})
print(course)
del course['java']
print(course)
print(course.keys())
print(course.clear())