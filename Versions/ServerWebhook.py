from mcstatus import JavaServer
from discord_webhook import DiscordWebhook
ip = "ip" #Your server's IP
server_name = "your server name"

#Server Informations
server = JavaServer.lookup(ip)
status = server.status()
motd = "your MOTD"

message = f"""Here are {server_name} Informations:
-Motd: {motd}
-Players Online: {status.players.online} / {status.players.max}
-Version: {status.version.name}
-Ping: {status.latency}
-Players (UUIDs): {status.players.sample}
"""

print("Here are the Server Informatons:")
print("Dolo's Bliss SMP")
print("Motd: ", motd)
print("Players online:", status.players.online, "/", status.players.max)
print("Version:", status.version.name)
print("Ping:", status.latency, "ms")


#Discord Webhook:
webhook_url = "your URL"
webhook = DiscordWebhook(url=webhook_url, content=message)
response = webhook.execute()
print(response.status_code)
