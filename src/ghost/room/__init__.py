"""room: the edge. The ONLY package allowed to import ``livekit``.

Job: subscribe to each participant's audio track, turn audio into core events,
and publish the agent's outgoing audio track. It holds no turn-taking logic;
it asks core what to do.

Planned: M4 (1-on-1 loop on a local LiveKit server), M5 (multi-party).
"""
