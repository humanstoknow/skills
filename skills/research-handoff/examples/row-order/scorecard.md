# Ticket-routing accuracy

Six synthetic support tickets have a team assignment in `labels.csv`. A router wrote one team prediction per ticket to `predictions.csv`.

Join the two files on `ticket_id`. Each ticket must appear exactly once in each file. Score one point per matching team, then divide by the number of assigned tickets. The order of either export may change.
