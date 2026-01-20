def guardian_client(api_key, section, from_date, timeout=30, retries=30):
    return f"Guardian {section} desde {from_date} con timeout {timeout}"


def ejemplo_arg(api_key, *args):
    print(f"api_key{api_key}")
    print(f"args: {args}")
    print(f"Type: {type(args)}")
    print("=======")


# ejemplo_arg("API_KEY", "Es", "Un", "ejemplo")
# ejemplo_arg("APIKEY", "hola", "mundo")


def sum_arg(*args):
    total = 0
    for arg in args:
        total += arg
    return total


def ejemplo_kwargs(**kwards):
    print(f"kwards {type(kwards)}")
    print(f"kwards:{kwards}")
    print("======")


# ejemplo_kwargs(api_key="DEMO", query="Noticias de Python", timeout=30, retries=3)
# ejemplo_kwargs(
#     api_key="DEMO_GUARDIAN",
#     section="Sports",
#     from_date="2020-10-20",
#     timeout=30,
#     retries=3,
# )
