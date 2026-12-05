from demoparser2 import DemoParser
from pathlib import Path

steamid = input("Specify your steamid:")
path_to_demofolder = input("Specify the path to your demo folder:")
path_to_demofolder = Path(path_to_demofolder)
demos = [f.name for f in path_to_demofolder.iterdir() if f.is_file()]

for demo in demos:
    try:
        path_to_demo = str(path_to_demofolder) + '\\' + demo
        parser = DemoParser(path_to_demo)
        events = parser.parse_event("chat_message")
        all_player_msgs = events
        my_msgs = events[events["user_steamid"] == steamid]
        html_my = my_msgs.to_html()
        html_all = all_player_msgs.to_html()
        html_filepath_my = Path("html_reports\\my_msgs_" + demo.replace(".dem", ".html"))
        html_filepath_my.parent.mkdir(exist_ok=True, parents=True)
        with open(html_filepath_my, "w", encoding="utf-8") as f:
            f.write(html_my)

        html_filepath_all = Path("html_reports\\all_player_msgs_" + demo.replace(".dem", ".html"))
        html_filepath_all.parent.mkdir(exist_ok=True, parents=True)
        with open(html_filepath_all, "w",encoding="utf-8") as f:
            f.write(html_all)  

    except:
        print("an error occured due to a faulty/empty demo file.")
