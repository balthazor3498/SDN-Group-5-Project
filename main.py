"""Web interface for pulling and viewing Cisco router configurations.

The app uses a network helper to pull the running configuration over SSH
and a backup helper to save it locally. Numbered buttons load saved
configurations into the viewer without reloading the page.
"""

from flask import Flask, redirect, url_for
from src.network.protocols import buildLINK
from src.utils.helpers import saveGOround
from pathlib import Path
from flask import Flask, Response, redirect, url_for



app = Flask(__name__)
router = buildLINK()
saveTECH = saveGOround()

@app.route("/")
def home():

    """Display the backup page with the pull form and numbered save slots.

    Slots 1–3 appear on the left of the configuration viewer, and slots
    4–6 appear on the right. The browser loads the selected slot into
    the viewer when a numbered button is clicked.
    """

    numSAVES = saveTECH.numSAVES()
    maxSAVES = saveTECH.maxSAVES


    return f"""
    <!DOCTYPE html>
    <html>
    <head>
        <style>
            body {{
                background-color: #0b1120;
                margin: 0;
            
            }}
            .stage {{
                display: flex;
                flex-direction: column;
                align-items: flex-start;
                gap: 15px;
            }}
            .witch-glass {{
                background-color: #111222;
                color: #fff;
                width: 300px;
                height: 300px;
                overflow: auto;
            }}
            .press-1 {{
                background-color: #b8860b;
                color: #ffffff;
                padding: 6px 10px;
                border-radius: 120px;
                border: none;
            }}
            .press-1:hover {{
                background-color: #ffd700;
            }}
            .layout {{
                display: flex;
                align-items: flex-start;
                gap: 30px;
                margin: 120px 30px 0;
    }}
        </style>
    </head>
    <body>
        <div class="layout">
    <div class="stage">
        <form method="post" action="{url_for('pull_config')}">
            <button class="press-1" type="submit">Pull running config</button>
        </form>

        <button class="press-1" type="button" data-save="1">1</button>
        <button class="press-1" type="button" data-save="2">2</button>
        <button class="press-1" type="button" data-save="3">3</button>
    </div>

    <div class="witch-glass">
        <h2>Running Config</h2>
        <pre id="save-content">Select a save to view.</pre>
    </div>

    <div class="stage">
        <button class="press-1" type="button" data-save="4">4</button>
        <button class="press-1" type="button" data-save="5">5</button>
        <button class="press-1" type="button" data-save="6">6</button>
    </div>
</div>
            </div>
        </div>
    <script>
        const buttons = document.querySelectorAll("[data-save]");

        buttons.forEach(button => {{
            button.addEventListener("click", function() {{
            
            button.animate(
                [
                    {{ backgroundColor: "#dc2626" }},
                    {{ backgroundColor: "#dc2626" }}
                ],
                300
            );
            
                if (!button.dataset.save) return;
                const saveNUM = parseInt(button.dataset.save,10);
                fetch("/save/" + saveNUM)
                .then(response => response.text())
                .then(data => {{
                    document.querySelector("#save-content").textContent = data;
                }});

            }});
        }});
    </script>
    </body>
    </html>    
    """

@app.route("/pull", methods=["POST"])
def pull_config():

    """Request the running configuration and pass it to the backup helper.

    This route handles the POST from the Pull running config button.
    It redirects to the home page after the backup helper returns.
    """


    live_cfg = router.show_running_config()
    saveTECH.keepSAVES(live_cfg)
    return redirect(url_for("home"))

@app.route("/save/<int:saveNUM>")
def get_save(saveNUM):

    """Return the saved configuration for a numbered slot as plain text.

    Args:
        saveNUM: The backup slot number from the URL.

    Returns:
        A plain-text Flask response. An invalid or empty slot returns
        a 404 response with a message for the viewer.
    """


    if not 1 <= saveNUM <= saveTECH.maxSAVES:
        return Response("Invalid save slot.", status=404, mimetype="text/plain")

     # Resolve the path relative to main.py so it works from any terminal folder.
    save_path = Path(__file__).resolve().parent / "backups" / f"save_{saveNUM}.cfg"

    try:
        config = save_path.read_text(encoding="utf-8")
    except FileNotFoundError:
        return Response(
            f"Save slot {saveNUM} is empty.",
            status=404,
            mimetype="text/plain",
        )

    return Response(config, mimetype="text/plain")





if __name__ == "__main__":
    app.run(debug=True)


#I need to update 

# from netmiko import ConnectHandler

# def thing():
#     device = {
#         'device_type': 'cisco_ios',
#         'host': 'devnetsandboxiosxec9k.cisco.com',
#         'username': 'dchero34',
#         'password': '',
#         'port': 22,
#     }
#     return device


# def get_running_config(device):
#     with ConnectHandler(**device) as devCONNECT:
#         return devCONNECT.send_command('show running-config')


# if __name__ == "__main__":
#     device = thing()
#     print(get_running_config(device)[:300])
