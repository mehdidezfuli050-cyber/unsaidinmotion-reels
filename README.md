# unsaidinmotion: publishing queue
99 reels, their covers and captions. `queue.json` holds the publish time of each one (3 a day, US Eastern 09:00 / 13:00 / 20:00).
Every post must be created with `is_ai_generated=true`. Reels that show a date keep their own day.
A cloud scheduled task publishes from this queue; media is served by GitHub Pages.
