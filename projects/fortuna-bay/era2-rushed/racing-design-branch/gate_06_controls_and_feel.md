# Fortuna Bay Street Racing: Road to 100
## Gate 6: Controls and the driving feel

*Status: PASSED by self-critic. Draft 1, 7 December 2026.*

**Goal.** Fix the inputs and the feel: three inputs to race at minute one, a deep driving model under them, and the sensations that make 300 km/h through traffic at night the best thing in the game.

**Pass criteria.**
1. Full control maps for controller, keyboard and mouse, and wheel.
2. Minute one needs three inputs or fewer (steer, throttle, brake).
3. Driving assists are defined, honest and never hidden help.
4. The handling model's feel targets are stated per drivetrain and speed.
5. Camera, audio and feedback targets that sell speed are listed with numbers.

---

### 6.1 Controller map (default)

| Input | Action | Hold or tap |
| --- | --- | --- |
| Left stick | Steer | Analogue |
| Right trigger | Throttle | Analogue |
| Left trigger | Brake / reverse | Analogue |
| A / Cross | Handbrake | Hold |
| X / Square | Shift down (manual) | Tap |
| B / Circle | Shift up (manual) | Tap |
| Y / Triangle | Look back | Hold |
| Right bumper | **Flash headlights** (challenge, Gate 60) | Tap; double-tap for three flashes |
| Left bumper | Nitrous (if fitted) | Hold |
| Right stick | Look around; click to change camera | Analogue / click |
| D-pad up | Headlights low / high / off | Tap |
| D-pad down | Hazards (used in the start ritual and to concede) | Tap |
| D-pad left / right | Horn / radio station | Tap |
| Left stick click | Clutch (manual with clutch option) | Hold |
| View / Select | Racer notebook (rivals, rumours) | Tap |
| Menu / Start | Pause (single-player only) | Tap |

Automatic gears are the default. Manual is an option. Manual with clutch adds clutch kicks and launch control by feel.

### 6.2 Keyboard and mouse

W throttle, S brake, A/D steer, Space handbrake, Shift / Ctrl shift up / down, F flash, Q hazards, N nitrous, C camera, mouse look, Tab notebook, H horn. Steering on keys uses a speed-sensitive ramp (0 to full lock in 0.25 s at 0 km/h, 0.6 s at 200 km/h) so a keyboard player can still thread traffic.

### 6.3 Wheel support

Full force feedback (self-aligning torque, kerb and joint thumps, tyre-scrub fade at the limit), 900° default rotation with per-car soft lock to the car's real lock (28° to 62° at the wheels from Gate 3), H-pattern and sequential shifters, clutch pedal, handbrake lever. Wheel players drive with all assists off by default.

### 6.4 Assists (honest help only)

Assists are settings, not secrets. They never touch Nerve, and they are shown at every pull-off: rivals can see your assists in your spec card, and some sneer at them (Gate 87).

| Assist | Settings | What it does | Cost |
| --- | --- | --- | --- |
| Steering help | Off, Light, Standard | Smooths steering input and counter-steers small slides | At Standard, slightly slower turn-in. No Nerve effect. |
| Traction control | Off, Sport, Full | Cuts power when wheels spin | Slower exits on powerful RWD cars |
| Stability control | Off, Sport, Full | Brakes single wheels to stop spins | Slower in fast bends; no drifting |
| ABS | Off, On | Stops wheel lock | Slightly longer stops on the best tyres |
| Braking help | Off, On | Shows nothing; brakes gently if a crash is certain | Only in Tier 1. Off from Tier 2 automatically. |
| Gears | Auto, Manual, Manual with clutch | — | Auto shifts are 0.1 s slower than a good manual shift |

**No racing line, no route line, no turn arrows, ever** (fixed rule). The only navigation is road signs, the city and your memory. For long point-to-point races (Gate 65), a racer can call out exits like a co-driver *only* if the player hired one (a crew member) and only in words, never on screen.

### 6.5 The handling model's feel targets

The driving model is a full tyre-and-suspension simulation tuned for a controller-friendly "simcade" feel: real weight transfer and slip, forgiving at the edge on a pad.

| Feel target | Value or behaviour |
| --- | --- |
| Limit warning | Tyres squeal from 85% of peak slip; a pad rumble from 90%. The player always hears the limit coming. |
| Slide recovery | A slide up to 25° of slip angle is catchable on a pad with Steering help Off; up to 35° with Light |
| FF character | Understeer at the limit; lift-off tuck-in usable; torque steer per trait |
| FR character | Neutral to oversteer on power; drift-able with the handbrake or a clutch kick |
| MR character | Fast turn-in, snap risk on lift mid-bend |
| RR character | Rear traction on exit; light front at high speed |
| AWD character | Stable, understeer on entry, powerful exits |
| Expressway stability | At 250 km/h and over, a 2 m lane change takes 0.6 to 1.0 s on a good car; a car with "Nervous at speed" twitches |
| Joints and ramps | Expressway expansion joints at 300 km/h unsettle soft and low cars (ride height matters) |
| Contact | Cars push based on mass; a van shoves a kei car; scrapes slow you by speed lost, not by a fixed penalty |
| Wet road | Grip ×0.70 on street tyres, ×0.60 on semi-slicks, ×0.80 on rain tyres (Gate 62) |

### 6.6 Selling speed

| Element | Target |
| --- | --- |
| Field of view | Chase camera 70° at rest, widening to 82° at 300 km/h |
| Camera shake | Rises from 200 km/h; spikes on joints and near misses |
| Motion blur | Sodium lights streak from 180 km/h |
| Near-miss audio | Doppler whoosh plus the traffic car's horn half the time |
| Engine audio | Each engine has its own recorded-style note, intake, exhaust, turbo flutter, supercharger whine, transmission whine (Gate 56) |
| Wind | Wind noise grows with speed; drops in tunnels where the engine roars |
| Tunnel effect | Exhaust echo ×1.8, lights strobe overhead |
| Cameras | Chase near, chase far, bonnet, bumper, cockpit (full interior, working gauges), and a rival-cam tap that shows the rival for 2 s |
| Haptics | Trigger resistance on the brake at ABS, engine pulse on the throttle near the limiter |
| HUD | Speed, gear, rpm, two Nerve bars, Pressure glow, nothing else. No minimap during a duel. |

### 6.7 Decisions

| ID | Decision |
| --- | --- |
| D-R20 | Flash is its own button (right bumper), so a challenge is one deliberate act |
| D-R21 | Assists are visible to rivals; no assist affects Nerve |
| D-R22 | No minimap during duels |

---

### 6.8 Critic pass

| # | Issue | Size | Fix |
| --- | --- | --- | --- |
| C-1 | "Braking help" that brakes before crashes is hand-holding, against the fixed rule. | **Medium** | Fixed: Tier 1 only, switches off at Tier 2. |
| C-2 | A co-driver calling exits could be a route line in disguise. | **Medium** | Fixed: hired crew member only, words only, long point-to-point only. |
| C-3 | Keyboard players can't thread traffic with on/off steering. | **Medium** | Fixed: speed-sensitive ramp (6.2). |
| C-4 | No minimap may make the Night Ring confusing outside duels. | Small | Ledger L-15: Gate 63 confirms signs and landmarks are enough; the minimap is allowed outside duels. |

**Verdict:** PASS after fixes C-1 to C-3.

Progress: 6 of 100 | Ledger: 15 small issues | Next: Gate 7 Damage, wear and repair.
