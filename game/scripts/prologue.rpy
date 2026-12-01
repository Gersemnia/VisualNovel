# Prologue - Enter Haven
#
# Visual and sound cues from the script are kept as comments:
#   # BG:     background (becomes "scene bg ...")
#   # SPRITE: character art (becomes "show ...")
#   # CG:     full-screen illustration
#   # SFX:    sound effect (becomes "play sound ...")

label prologue:

    # BG: Open sea, dense fog, night sky. Cold blue-grey palette, minimal visibility
    # SFX: creaking wood, water lapping against hull, distant low wind

    "{i}January 14th, 2004{/i}"

    "I couldn't see much beyond the bow of the boat. The fog sat atop the water, blurring the line between sea and sky."

    "I've sailed this route more times than I can count. Holidays, birthdays, the handful of visits I could carve out between cases."

    "This time felt different. Like I was heading somewhere I had no business going."

    "There was a cold weight sitting in my chest, one I didn't recognize."

    # SPRITE: Sailor - neutral, hands on wheel, facing away from camera
    # SFX: steady low engine hum beneath dialogue

    sailor "We're almost there, mate."

    soren "Good. Sitting's exhausting."

    sailor "Try standing at this wheel for twelve hours straight!"

    soren "I'll pass. Physical prowess was never really my department."

    sailor "Heh."

    "I'd only met him that morning. My previous trips home were always crowded shuttle boats, full of other people's noise. It's easy to blend in and disappear into your own thoughts. Here, there was nowhere to hide. Just him, me, and the fog."

    soren "How long have you been doing this? The ferrying, I mean."

    sailor "A while."

    soren "That's not a number."

    sailor "No. It ain't."

    # SFX: engine hum drops slightly, a beat of near-silence

    "His eyes stayed fixed on the water. Flat. Unreadable. His hands never stopped moving on the wheel."

    sailor "How are you feeling? Nervous?"

    soren "How many times do you think I've done this?"

    sailor "Not enough, clearly. You're jitterin'."

    soren "Hmph."

    sailor "I'm just teasing ya. I'd rather take a leaky boat through a galestorm than do your job, mate. Seein' a body just laid out there…"

    soren "It's less dramatic than you'd think. Mostly paperwork."

    sailor "Heh. Mostly."

    soren "Mostly."

    "I realized, somewhat absurdly, that I hadn't seen his face once since we'd left the dock."

    # BG: Island silhouette emerging through fog, mountain ridgeline first, then faint rooftop shapes
    # SFX: wind picks up slightly; a low, distant foghorn-like groan

    "We kept closing the distance. The island came into shape slowly, low and grey through the fog. Mountains first, then the vague suggestion of rooftops. Above it all, cutting clean through the mist where nothing else could, a single beam swept once across the water."

    # SFX: soft mechanical groan, the lighthouse beam's rotation

    "The lighthouse."

    # CG: Søren pulls a worn photograph from his coat pocket, a family picture
    # SFX: brief silence — engine hum and wind fade under this beat

    "I put it away before I let myself look too long."

    soren "Doesn't seem like there's much activity. Is the island on lockdown?"

    sailor "Not officially. People are scared, mate. Doors shut after sundown, people only leave for bare essentials."

    soren "Small islands run on routine. People leaving for the market before dawn, kids walking home alone while their parents finish up work, that's the rhythm of a place like this. Whoever did this broke the rhythm. That's hard to undo."

    "I let the thought go. There'd be time for it later. I looked up."

    # BG: Aurora colors bleeding faintly through the cloud cover above

    "The sky hadn't changed, at least. Streaks of violet and green bled slowly across the dark, indifferent to everything happening beneath them. I almost resented it for that."

    sailor "Before we dock, let me make one thing clear, mate."

    # SFX: engine hum cuts out entirely

    "The wheel had gone still under his hands. For the first time since we'd left, he wasn't looking at the water. He was looking at me."

    sailor "I'm not coming back unless I know you caught the bastard."

    sailor "Place like this doesn't sit right in me no more. Hasn't in a long while."

    soren "...I'll keep that in mind."

    # SFX: engine hum resumes, quieter than before

    "We arrived not long after."

    # ---- scene break ----

    # BG: Dock approaching, dim lantern light, silhouettes of pier posts through fog
    # SFX: engine slowing to idle, water lapping against dock pilings

    "The boat slowed as the port came into view."

    "I stood, took my suitcase in one hand, reached for my wallet with the other."

    sailor "Nah, mate. Job feeds me plenty."

    menu:
        "Consider it hazard pay. For the conversation, if nothing else.":  # Playful
            soren "Consider it hazard pay. For the conversation, if nothing else."
            sailor "Tch…"

        "Take it. Not many would've made this trip with me.":  # Sincere
            soren "Take it. Not many would've made this trip with me."
            sailor "...If ya insist."

    # Both branches converge here.
    # SFX: coin/cash exchange, brief

    "He grabbed the cash and shook my hand, a tight grip coming from his callused hands."

    sailor "Thank you, mate. Watch your back out there. You're gonna be a prime target the moment you're on ground."

    soren "I'll be fine."

    # SFX: footsteps on wooden dock

    "I stepped onto the dock. A figure was approaching from a distance."

    sailor "Alright. See you on the other side."

    # SPRITE: Søren portrait slides in
    # SFX: boat engine fading into the distance behind him

    "He turned back toward the water and said nothing more. I hadn't gotten the chance to say goodbye."

    "I closed my eyes for a moment, just to steady myself, before the footsteps got close enough to matter."

    # BG: Full island reveal, dark silhouettes of buildings, mountain shadow, snow-covered ground
    # SFX: distant wind, snow crunching underfoot, the boat's engine now inaudible

    "Setting foot on the island stripped away whatever wonder I'd had looking at it from the outside."

    "Everything was dark and gloomy. The mountains cast a shadow over everything as far as the eye could see. The buildings were reduced to outlines in the obscurity, husks now, devoid of any life. The bright white snow was the only thing guiding my vision."

    "This used to be the one place I could call a haven."

    "I didn't know yet what it was going to be instead."

    # END OF PROLOGUE

    return
