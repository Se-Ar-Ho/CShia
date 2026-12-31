from ..parser import Command

_HELP = """\
CShia built-ins:
  echo "text"
  color <red|green|yellow|blue|magenta|cyan> "text"
  help [command]
  finish | close | exit | quit     - leave the REPL

cd commands:
  cd create folder path = "..." name = "..."
  cd delete folder path = "..." name = "..."
  cd create file   path = "..." name = "..." content = "..."
  cd read   file   path = "..." name = "..."
  cd delete file   path = "..." name = "..."
  cd list          path = "..."
  cd copy from = "..." to = "..."
  cd move from = "..." to = "..."

sys commands:
  sys info
  sys storage
"""


def handle(cmd: Command) -> str:
    if cmd.positional:
        topic = cmd.positional[0].lower()
        if topic == "cd":
            return "Use 'cd' commands; see the top-level 'help' for examples."
        if topic == "sys":
            return "sys info | sys storage"
    return _HELP
