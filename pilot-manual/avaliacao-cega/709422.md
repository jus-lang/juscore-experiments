```jus
contract TimeLockVault

inductive State where
  | Locked
  | Claimed
end

structure Storage where
  owner      : Address
  unlockTime : Timestamp
  state      : State
end

entry deposit()
  requires storage.state == Locked
  requires ctx.amount > 0mutez
  ensures  result.storage.state == storage.state
  ensures  Ops.total(result.ops) == 0mutez
:=
  { ops := [], storage := storage }

entry withdraw()
  requires ctx.sender == storage.owner
  requires ctx.now >= storage.unlockTime
  requires storage.state == Locked
  requires ctx.amount == 0mutez
  ensures  result.storage.state == Claimed
  ensures  Ops.sentTo(result.ops, storage.owner) == ctx.balance
  ensures  Ops.total(result.ops) == ctx.balance
:=
  { ops     := [transfer(storage.owner, ctx.balance)],
    storage := { storage with state := Claimed } }
```