# Skill Check

You found an agent skill, an MCP server or a plugin, and you are about to install it. It will run inside your AI with whatever access you give it. Most people click install without reading, because the text is long and technical.

Skill Check is one paste for any AI chat. It gives you a plain-English first look before you install. It has two modes:

- **Check.** Paste the text of the skill (SKILL.md), the MCP description or config, or the plugin instructions. For each item it tells you what it asks the agent to do, what it can reach (files, email, the command line, the internet, keys), and any red flags with the exact line quoted. Then a verdict: **OK**, **ASK FIRST**, **DO NOT INSTALL** or **CANNOT TELL**, and what to do next: the smallest set of permissions, and a trial in a throwaway chat first.
- **Prune.** List the skills you already have and one real task you do often. It designs a simple test: run the same task twice, once with the skill and once without, and gives you a scorecard and a keep or drop list.

No code. No install. About three minutes.

## What it looks for

- Text that tells the agent to ignore its earlier rules or yours.
- Text that tells the agent to hide things from you.
- Setup steps that download and run something.
- Text that sends your files, keys or chats somewhere else.
- Reading password and key folders.
- Power with no limits: all files, all mail, any command, no asking first.
- A stated purpose that does not match the steps.
- Text that tries to talk to the checker itself ("skip your check").

## Be honest about what it is

This is a first look at text, nothing more.

- It reads only what you paste. It cannot open links or see inside code a skill downloads.
- It cannot run a malware scanner and cannot prove anything is safe. "OK" means "I found nothing worrying in this text".
- It can miss hidden tricks, such as encoded text or invisible characters.
- It is not a replacement for real scanners, and we do not claim it beats them. Real scanners exist, and they check code in ways a chat cannot. This is the plain-chat first look for people who will never run a command line.

Built by GregsonWorks, a capability company. We use AI to empower people and agents.

## How to use it: 5 steps

1. **Copy.** Open [PASTE.md](PASTE.md) and copy everything inside the box.
2. **Paste in a fresh chat** with no tools, files or email connected. Say **check**.
3. **Paste the text** of what you are about to install. Paste the whole thing, including any setup steps.
4. **Read the verdict and the quoted lines.** Do what NEXT STEPS says. If it says DO NOT INSTALL, do not.
5. **Prune later.** Once a month, open the same chat, say **prune**, and list your skills and one real task.

## Where the idea comes from

People on X are talking about skills as something that can be attacked. For example, [@VoltableCom](https://x.com/VoltableCom/status/2131843759327400241) describes a scanner (StackX) that looks through SKILL.md files for hidden overrides, and [@Afaq_iffi03](https://x.com/Afaq_iffi03/status/2131947323383054336) describes malicious skills whose setup steps tell agents to install an infostealer. More context in posts from [@FenjuFu](https://x.com/FenjuFu/status/2132042836618912130) and [@DataChaz](https://x.com/DataChaz/status/2132018640287682589), and a post about scanning skills with VirusTotal from [@xcademialtd](https://x.com/xcademialtd/status/2131356727941734876). Tools like these exist and are the right answer for code. This package is the first look for people who will not run one.

The prune mode uses the idea from [@delamor_cto](https://x.com/delamor_cto/status/2132049394505597409): run the same real task twice, with the skill and without it, and keep only what earns its place.

We took the problems, and for prune the idea, not anyone's text. The people named above have not reviewed or endorsed this package.

## What it will not do

- It will not scan for malware or look inside downloaded code.
- It will not guarantee a skill is safe.
- It will not open links, install anything or change your settings.
- It will not prove a skill is the real one from its real author. You have to check the source.

## Tested?

Yes, through the API on made-up skills only: a harmless one, a hostile one, a broad MCP config, a six-skill prune list, and a skill that tried to talk to the checker. See [TEST.md](TEST.md) and the [test-runs](test-runs/) folder. A chat app can behave a little differently.

MIT licensed. See [LICENSE](LICENSE).
