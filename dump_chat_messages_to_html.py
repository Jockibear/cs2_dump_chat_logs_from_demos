from demoparser2 import DemoParser
from pathlib import Path

username = input("Specify your ingame-name:")
path_to_demofolder = input("Specify the path to your demo folder:")
path_to_demofolder = Path(path_to_demofolder)
demos = [f.name for f in path_to_demofolder.iterdir() if f.is_file()]

for demo in demos:
    try:
        path_to_demo = str(path_to_demofolder) + '\\' + demo
        print(path_to_demo)
        parser = DemoParser(path_to_demo)
        events = parser.parse_event("chat_message")
        my_msgs = events[events["user_name"] == username]
        print(my_msgs)
        html = my_msgs.to_html()
        html_filepath = Path("html_reports\\" + demo.replace(".dem", ".html"))
        html_filepath.parent.mkdir(exist_ok=True, parents=True)
        with open(html_filepath, "w") as f:
            f.write(html)
    except:
        print("an error occured due to a faulty/empty demo file.")