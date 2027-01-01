# Room (open; one implementation runs it)

A room is a named set of channels. Work can happen with no room at all; a room is one adapter, never the
only path to intake, questions or hand-over.

Requirements:

1. A channel carries one kind of thing in one direction: text in, text out, audio in, audio out, video in,
   video out, files, events. Channels of a room are listed, not implied.
2. A participant is an identity granted some of the room's channels. Speaking is holding an audio-out
   channel; seeing is being granted a video-in channel. A participant with no media grants still takes part
   through text and files.
3. What flows on a media channel is a stream. It is never required to be turned into text first. A harness
   that cannot take a stream is given the same content as a file or a description, and the record marks
   which it was given.
4. A participant does not receive its own output back on its input channels.
5. Acts are commands, not messages: claiming, submitting, reviewing and accepting are recorded acts whether
   or not anyone says so in a channel. A message in a room never counts as an act by being worded like one.
6. A room has a transcript for the channels that can have one, and says which channels it does not record.
7. What a participant may see is the union of its channel grants and nothing else (see privacy scope).
8. Delivery is stated per channel: whether a message is kept for a participant who was absent, for how
   long, and how that participant learns it missed something.

Not settled: how a room names its channels so two implementations agree; how a live conversation (mode in
[the spec](../README.md), section 3) maps onto a run record.
