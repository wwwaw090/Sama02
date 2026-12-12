# Normalize rules

1. **Dates become request numbers.** In cols H, I, J, K, N, U a date is replaced by the Request No. found in the MECH-RFI sheet (RFI xlsx), or in the M.TR test report xlsx when the Action Code is B. J (GF water supply installation) comes from the RFI file, K (GF water supply testing) from the M.TR file. Test cells in col I use the style `M.TR.#NNN`.
2. **Primes.** A type gets a prime (A', B', C') when the villa's plan shows an "M" beside the type code. The plan is read by the person; never infer a prime. Leave existing primes untouched.
3. **`محتاج ريفجن`** (needs revision) counts as blank. Keep the text, list it.
4. **`متقدم`** marks a request that must be processed and updated today. Look it up in the RFI / M.TR files; if found, replace with the request number; if not found, leave the mark and it stays on the today queue. It counts as blank until replaced.
5. A date with no matching request stays as it is and is reported, never guessed.
