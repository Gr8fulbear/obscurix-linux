"""Single source of command names, guidance, usage, help and status."""
from dataclasses import dataclass

@dataclass(frozen=True)
class Command:
    name: str
    aliases: tuple[str, ...]
    joke: str
    usage: str
    reference: str
    status: str = "planned"
    display: str = ""

def coreutil(name):
    return f"https://www.gnu.org/software/coreutils/manual/html_node/{name}-invocation.html"

COMMANDS = (
    Command("peek", ("ls",), "Directory enumeration is a known attacker technique. Incident reported.", "peek [-a] [-l] [PATH]", coreutil("ls"), "implemented"),
    Command("relocate", ("cd",), "Unauthorized movement violates zero trust. Backward navigation is still movement.", "relocate [PATH]", "https://www.gnu.org/software/bash/manual/html_node/Bourne-Shell-Builtins.html", "implemented"),
    Command("whereami", ("pwd",), "Disclosure of your current location violates filesystem privacy policy.", "whereami", coreutil("pwd"), "implemented"),
    Command("identify", ("whoami",), "Identity withheld for security reasons.", "identify (proposed)", coreutil("whoami")),
    Command("possiblycopy", ("cp",), "Duplication increases your attack surface.", "possiblycopy SOURCE DEST (planned)", coreutil("cp")),
    Command("misplace", ("mv",), "Relocation is a fundamental security control.", "misplace SOURCE DEST (planned)", coreutil("mv")),
    Command("seek", ("find",), "This command contradicts our security model.", "seek [PATH] [-name PATTERN]", "https://www.gnu.org/software/findutils/manual/html_mono/find.html", "implemented"),
    Command("guess", ("grep",), "Predictable matches compromise confidentiality.", "guess PATTERN (planned)", "https://www.gnu.org/software/grep/manual/grep.html"),
    Command("prettyplease", ("sudo", "sudont"), "With great privilege comes great paperwork. Ticket approved for simulation only.", "prettyplease [REQUEST]", "https://www.sudo.ws/docs/man/sudo.man/", "simulated"),
    Command("wregret", ("wget",), "Downloading external content is discouraged.", "wregret URL (planned)", "https://www.gnu.org/software/wget/manual/wget.html"),
    Command("apt contemplate", ("apt update",), "Updates require a risk assessment.", "apt contemplate", "https://manpages.debian.org/stable/apt/apt.8.en.html", "simulated"),
    Command("requestconsent", ("touch",), "Obtain consent from the file owner.", "requestconsent PATH (proposed)", coreutil("touch")),
    Command("terminate-request", ("kill",), "Human Resources approval required.", "terminate-request PID (proposed)", "https://www.gnu.org/software/bash/manual/html_node/Job-Control-Builtins.html"),
    Command("chmodnt", ("chmod",), "Permission changes are inherently suspicious. Mode 777 promotes you to fictional CISO; permissions remain unchanged.", "chmodnt MODE PATH (planned)", coreutil("chmod"), display="chmodn't"),
    Command("integrity-review", ("fsck",), "Please refrain from inappropriate language.", "integrity-review (proposed)", "https://manpages.debian.org/stable/util-linux/fsck.8.en.html"),
    Command("declassify", ("man", "help"), "Documentation is withheld to prevent information leakage.", "declassify [COMMAND|SEARCH TEXT]", "https://manpages.debian.org/stable/man-db/man.1.en.html", "implemented"),
    Command("escape", ("exit",), "Your departure requires administrator approval. Approval automatically granted.", "escape", "https://www.gnu.org/software/bash/manual/html_node/Bourne-Shell-Builtins.html", "implemented"),
    Command("verifyself", ("ping localhost",), "Internal reconnaissance detected.", "verifyself (proposed)", "https://manpages.debian.org/stable/iputils-ping/ping.8.en.html"),
)

def describe(command, humor=True):
    joke = f"SATIRE: {command.joke}\n" if humor else ""
    return (f"{joke}Equivalent: {command.name} [{command.status}]\n"
            f"Usage: {command.usage}\nReal help: {command.reference}")
