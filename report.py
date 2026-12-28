def main():
    spacecraft = {"name": "james web"}
    spacecraft.update({"distance": 0.01, "orbit":"sun"})
    print(create_report(spacecraft))


def create_report(spacecraft):
    return f"""
    ========= report =========

    name: {spacecraft.get("name","unknown")}
    distance: {spacecraft.get("distance","unknown")} AU
    orbit : {spacecraft.get("orbit","unknown")}
    
    """


main()