# Project decisions

## Games and Animation

Current for third-party sources in this skill. User request of 2026-12-31 accompanying [the game development list](https://x.com/JamesDa55049936/status/2138417351460864376).

> Make sure the GitHub repositories and other things you cite to use or include as subrepos DONT install viruses on my system

## AI UGC

Current scope for `goosnav-ai-ugc`. User request of 2026-12-31 accompanying [Simone Canc’s post](https://x.com/simonecanciello/status/2138364230340600060).

> I want to be able to make scripts and videos like this via this skill. Don’t just copy the prompt, determine exactly what made it work and integrate it into a skill that can generate any type of AI UGC video, not just the particular one in this

### Sound under speech

Current for AI UGC. User follow-up of 2026-12-31 accompanying [Kevin’s post](https://x.com/heyitskevinai/status/2137195483001196890).

> One additional thing that is critical is that I don’t think AI can quite get voices great, so I think having some very slight background music may help. Alternatively, there should be some noise or some slight ambience. This needs to be not distracting at all, and it cannot be really noticeable.

### Picture finish

Current aesthetic and export goal for AI UGC, user follow-up of 2026-12-31 with [Maxxmalist’s article](https://x.com/maxxmalist/status/2052384941057482906).

> We also need ways to ensure that the videos are not extremely perfect. They cannot be flawlessly perfect because then it is instantly recognizable as AI. Additionally, I would also think that it is necessary to run the videos through a final filtering pass where you add some sort of noise overlay or some sort of filter. This would be critical for getting rid of any embedded video watermarks or other things. It should still look like the same video, but it just needs to have some processing done on it so that it is not exactly the same video that was outputted by the engine

The user wants a natural-looking processed deliverable. Filtered exports can still contain embedded marks. Keep the original, check provider conditions and use an authorized clean export for visible branding.

### Provider choice and cost

Current for AI UGC, user follow-up of 2026-12-31.

> Ideally, I would rather not use weird video models from small firms that we don’t really know much about. Going directly to large firms like Google is optimal or using mid journey or Meta or Higgs field or elevenlabs.
>
> I’d rather create a system that layers providers and have them do particular things or improve content and stuff like that then go to a smaller provider that probably just serves as a rapper for the larger providers, thus making more more money by up charging
>
> The skill should try to get around the middleman and keep the costs low

### AI UGC quality reference

Current for creator-style product performance. User follow-up on [Sophie's clip](https://x.com/sophienavarrett/status/2138726635830473118/video/1), 2027-01-01.

> This is the final nail in the coffin: this is the goal for good ai UGC content

## Viral Content Finder

Current for `goosnav-viral-content-finder`. User request of 2026-12-31.

> The goal is for this skill to help an AI find the most viral posts in a niche or under a topic or something like that. Ideally, this would find trends and great videos that actually worked so that it could be something easy to copy and imitate.

> Ideally, there are many other ways to do this and ideally you could do it for free or for very inexpensive.

> The core functionality is finding really good short form, video content, ideally stuff that can be replicated.

Follow-up on [Vlad Svitanko’s post](https://x.com/vladsvitanko/status/2137172933818876190), 2026-12-31.

> I’m not sure if we have a virality skill, but it would be great to integrate this into the virality skill if it has not been done already, as well as any other best practices.

## Audit and Quality Control

Current for the skill pack. User direction on 2027-01-01 for the [two entry points](https://github.com/goosnav/goosnav-skill-pack/commit/7b82537c62862521eea1310f8528a6d8415dcaca).

> Audit should include the quality control skill under the umbrella. Both of these skills should be included in the master skill as well.

> Basically, I would like there to be a finite number of master skills that I call so I don’t need to call each of these little sub skills

## Existing systems and design criticism

Current for the skill pack. User direction on 2027-01-01. [Implementation](https://github.com/goosnav/goosnav-skill-pack/commit/68d8c52efbc6de1b3c9b26fcba48a17dde078012).

> It doesn’t optimize for some single variable or some stupid unit test, it figures out what the actual objective is and what the ideal output is.

> If making Goosnav branded and Goosnav LLC work, default to the design methodology skills that already exist.

> For the design methodology I need it to look at genuinely great work of art and websites and stuff.

The selected scope covers broad audits and drift recovery. Keep reversible local repair and sanitized development records as the default for those requests. Respect explicit read-only limits. Preserve other projects’ identities and choose a new visual direction from the audience or subject when needed.
