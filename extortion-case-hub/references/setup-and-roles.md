# Setup and roles

Back to [SKILL.md](../SKILL.md). This page describes how a bus line company prepares its NAS so the Skill has something to read. The Skill is built only for bus lines: one company, one route, its owner, drivers and fare collectors. Accounts, folders, permissions and phone backup are standard NAS features; the Skill does not create or change them.

## Who does what

| Role | What they do | What they can see |
|---|---|---|
| Member (driver or fare collector) | Stores threat material in their own folder | Their own folder, their own driver report and the line's indicator file: counts and match codes, never other members' names, files or quotes |
| Administrator (owner, manager or association leader) | Asks for company reports, saves the line's indicator file where members can read it, keeps the details behind each match code, decides what to hand to another company | The member folders the NAS lets them open |
| Authorities | Receive a report only if a member or the administrator decides to report, and may ask the administrator about a match code | Only what is handed to them |

## One-time setup

1. The administrator creates one NAS account per member and one case folder with a subfolder per member. Each member can open only their own subfolder.
2. Each member installs the NAS mobile app and turns on backup of the phone folders where chat voice notes, chat images and screenshots are stored, pointing to their subfolder. Backup runs when the phone joins the depot wireless network, so it uses no mobile data.
3. The administrator creates a shared folder that every member can read but not change, for the line's indicator file. After each company report, the administrator exports the indicator file there.
4. The administrator stores a route file in the case folder: an ordered list of the stops and main streets of the route, one per line.
5. Optional, for the photo album extra: the administrator adds the case folder to the folder scope of the NAS photo app (Photos, Settings, Folder Scope) so that its images are indexed. Without this, the Skill reports that the album cannot be created and does nothing else.
6. When evidence is copied to the NAS from another device, copy it as an archive and extract it on the NAS when possible, so file dates are kept. If dates show the copy day, the timeline still uses the dates written in file names, screenshots, chats and photo metadata.

## Daily use by members

- Nothing to do when backup is on. Material is copied before a frightened member deletes it from the phone.
- To add a full conversation, the member exports the chat with media from the chat app into their subfolder.
- After a threatening phone call, the member records a short voice memo saying the date, time, caller number if seen, the amount and the deadline. The Skill labels it as a member statement.
- Whenever they want, the member asks for their own driver report, giving the path of the line's indicator file to see which of their indicators also appear in other cases of the line.

## What is not captured

- View-once and disappearing messages.
- Phone calls themselves; only the memo the member records afterwards.
- Anything a member chooses not to store. Participation is the member's decision.

## Privacy defaults

- A member never sees another member's name, folder, files or quotes. The line's indicator file has only values, match codes and counts of cases.
- Company reports use pseudonyms unless the administrator chooses real names, and stay with the administrator.
- Reports have no legal value. Whether to report, and to whom, is the decision of each member; the Skill never pushes anyone to report.
- The indicator exchange file never contains member data.
- Nothing leaves the NAS unless a person copies it out.
