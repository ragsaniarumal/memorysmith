# Limitations

## Selection heuristics are interpretable, not learned

The selective memory policy uses lexical cues for importance and novelty.

It is intentionally easy to inspect, but it can miss subtle information that lacks obvious personal, event or temporal markers.

## TF-IDF is lexical

A retained memory can be semantically relevant while sharing few words with the query.

Embedding retrieval is a natural extension.

## Evidence retrieval is not answer correctness

Retrieving the supporting turn is necessary for many questions but does not guarantee that a model will reason correctly over it.

Temporal and multi-hop questions can still fail after correct retrieval.

## LoCoMo conversations are benchmark data

Performance on ten long benchmark conversations does not prove that the same policy works for every real assistant or user.

## Memory budgets are simplified

A real system would budget tokens or bytes rather than count every turn equally.

## Update-aware profile facts require explicit keys

The included supersession layer demonstrates state replacement, but the base project does not claim to automatically extract every mutable user fact from free-form conversation.

## Privacy

A real persistent memory system needs controls for consent, deletion, retention and sensitive information. The benchmark code does not replace those product requirements.
