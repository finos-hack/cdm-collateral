## User

I think our goal is to make sure that the contract logic is 1. Agreed by all deal members + authorized observer(s) and
2. is immutable once agreed and 3. is executed (evidence of execution of that very logic). We decided that using smart
contracts exposes too much to the entire chain and pushed this to Java, losing much of the requirements. Is there a
way to use small (members+observers) chains running on top of the big chain?

## Maintainer

Option B: a private EVM per deal, executed by the members, carried in envelopes on the big chain. Opening fixes the
bytecode hash, signed by every member; amendment needs every member; acknowledgements attest the private state root.
Open items: 1. replace the Java replay with option B? 2. observers sign, or see and verify the hash? 3. assess Pente?

## User

1. yes 2. can see and verify the hash 3. yes
