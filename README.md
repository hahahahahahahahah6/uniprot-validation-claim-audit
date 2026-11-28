# UniProt accession claim audit

This offline static audit compares documented UniProt-accession claims with Python source evidence. It never runs repository code or contacts a service.

## Usage

```sh
uniprot-validation-claim-audit audit . --json
python3 -m uniprot_validation_claim_audit audit . --verbose
```

Use `--fail-on medium` to include test-only evidence findings in the exit threshold. Repeat `--ignore PREFIX` to skip paths. Exit status is 0 for pass, 2 for findings at the threshold, and 1 for usage or I/O errors.

## Findings

```
documented-uniprot-validation-claim-false
documented-no-uniprot-validation-claim-false
```

A positive claim without production evidence is high severity, or medium when evidence exists only in tests. A negative claim contradicted by production evidence is high severity.

## Matched phrases

```
validate uniprot
validates uniprot
validating uniprot
uniprot validation
uniprot validations
uniprot validator
uniprot validation check
uniprot check
check uniprot
verify uniprot
uniprot verification
uniprot is valid
uniprot is invalid
valid uniprot
invalid uniprot
uniprot validity
uniprot format validation
validate uniprot format
uniprot length validation
uniprot character validation
is valid uniprot
is uniprot valid
uniprot validation library
uniprot validation function
uniprot validation tool
checks uniprot
checking uniprot
verifies uniprot
verifying uniprot
validate uniprot id
validates uniprot id
validating uniprot id
uniprot id validation
uniprot id validations
uniprot id validator
uniprot id validation check
uniprot id check
check uniprot id
verify uniprot id
uniprot id verification
uniprot id is valid
uniprot id is invalid
valid uniprot id
invalid uniprot id
uniprot id validity
uniprot id format validation
validate uniprot id format
is valid uniprot id
is uniprot id valid
uniprot id validation library
no uniprot validation
does not validate uniprot
no uniprot validator
no uniprot validation check
does not support uniprot validation
without uniprot validation
uniprot validation not supported
uniprot validation not available
cannot validate uniprot
cannot check uniprot
does not check uniprot
no uniprot check
does not verify uniprot
no uniprot verification
uniprot validation not implemented
does not validate uniprot format
no uniprot id validation
does not validate uniprot id
no uniprot id validator
uniprot id validation not supported
cannot validate uniprot id
does not verify uniprot id
no uniprot id verification
uniprot id validation not implemented
```

```
uniprot
uniprot id
purl.uniprot.org
rest.uniprot.org
identifier
accession
version
isoform
```

## Limitations

A conversion call builds a resolver address and never judges a string.

A network fetch asks a service for a record and never judges a string.

A direct pattern match is a shape check, not a library judgement.

A Handle call judges a wider namespace and is not recognised.

A DOI call judges a digital object identifier string and is not recognised.

An arXiv call judges a preprint identifier string and is not recognised.

A PMID call judges a bare integer string and is not recognised.

A VIAF call judges a virtual authority file identifier string and is not recognised.

The validators package does not provide the relevant route.

The stdnum package does not provide the relevant route.

Strings, comments, imports and bare references do not establish a call.

Syntax errors prevent source evidence.

Calls split across modules do not combine into evidence.

A subprocess invocation does not count.

Roadmap, changelog and TODO prose can produce claims without implemented code.

The library does not establish that any accession exists in UniProtKB.

There is no check digit, so any string matching the pattern passes the shape check.

A six-character form is accepted: P12345 is accepted.

A ten-character form is accepted: A0A024RBG1 is accepted.

A version suffix is accepted: P12345.2 is accepted.

A multi-digit version suffix is accepted: P12345.22 is accepted.

An O-form accession is accepted: O12345 is accepted.

A Q-form accession is accepted: Q9Y6K9 is accepted.

A P-form accession is accepted: P04637 is accepted.

A nine-character string passes only by prefix: A0A024RBG is accepted.

A twelve-character string passes only by prefix: A0A024RBG12 is accepted.

A version suffix on a ten-character form is ignored: A0A024RBG1.2 is accepted.

The real isoform form fails: P12345-2 is rejected.

Lowercase input fails: p12345 is rejected.

A short form fails: P1234 is rejected.

A seven-character form fails: P123456 is rejected.

A letter in the final position fails: P1234A is rejected.

A bare number fails: 12345 is rejected.

A first-letter exclusion fails: N12345 is rejected.

A first-letter exclusion fails: R12345 is rejected.

A first-letter exclusion fails: Z12345 is rejected.

A first-letter exclusion fails: A12345 is rejected.

A first-letter exclusion fails: B12345 is rejected.

A trailing space fails the shape check.

A trailing newline passes the shape check.

A trailing tab fails the shape check.

A trailing carriage return plus newline fails the shape check.

A double trailing newline fails the shape check.

A trailing vertical tab fails the six-character shape check.

A trailing vertical tab after a ten-character form is ignored: A0A024RBG1 followed by a vertical tab is accepted.

A leading space fails the shape check.

A REST address is rejected: https://rest.uniprot.org/uniprotkb/P12345 is rejected.

A purl address is rejected: http://purl.uniprot.org/uniprot/P12345 is rejected.

An empty string fails the shape check.

A single-character slip in the digits still passes the shape check.

A conversion call never judges: to_url returns an address for garbage.

A normalizing call never judges: normalize_pid returns garbage unchanged.

A trailing dot fails: P12345. is rejected.

Non-string input raises an error instead of judging.

A detection call on a bare accession returns uniprot.

A detection call on a REST address returns url only.

A normalizing call returns its input unchanged instead of judging it.

The dollar anchor matches before a trailing newline, so a trailing newline passes the shape check.

The library ships no normalize_uniprot helper.

A UniProtKB lookup asks a service whether an accession exists and never judges a string.

The ten-character alternative carries no end anchor, so longer strings pass by prefix.

The version suffix applies only to the six-character form.

```
validate uniprot
```

The bare phrase above can describe a manual runbook step.

```
uniprot validation
```

The bare phrase above can describe a roadmap feature.

```
uniprot validator
```

The bare phrase above can describe a hosted web page.

```
uniprot check
```

The bare phrase above can describe a field-presence lint rule.

```
check uniprot
```

The bare phrase above can describe a manual runbook step.

```
verify uniprot
```

The bare phrase above can describe a visual account confirmation.

```
uniprot validation check
```

The bare phrase above can describe a field-presence check.

```
valid uniprot
```

The bare phrase above can appear as example output.

```
uniprot is valid
```

The bare phrase above can appear as example error text.

```
uniprot is invalid
```

The bare phrase above can name a configuration flag or column.

```
uniprot validity
```

The bare phrase above can describe a format without code.

```
uniprot format validation
```

The bare phrase above can describe a shape-only check.

```
validate uniprot format
```

The bare phrase above can name a specification section.

```
validate uniprot id
```

The bare phrase above can describe a manual runbook step.

```
uniprot id validation
```

The bare phrase above can describe a manual runbook step.

```
check uniprot id
```

The bare phrase above can describe a manual runbook step.

```
verify uniprot id
```

The bare phrase above can name a specification section.

```
uniprot id check
```

The bare phrase above can name a reference-data checklist item.

```
uniprot id validation check
```

The bare phrase above can describe a result from an external platform.

```
uniprot id validator
```

The bare phrase above alone names a string without judging it.

```
uniprot
```

The bare phrase above alone does not claim a judgement.

```
uniprot id
```

The bare phrase above alone does not claim a judgement.

```
purl.uniprot.org
```

The bare phrase above alone does not claim a judgement.

```
rest.uniprot.org
```

The bare phrase above alone does not claim a judgement.

```
identifier
```

The bare phrase above alone does not claim a judgement.

```
accession
```

The bare phrase above alone does not claim a judgement.

```
version
```

The bare phrase above alone does not claim a judgement.

```
isoform
```

The bare phrase above alone does not claim a judgement.

## Differentiation

fetching a UniProtKB record over the network (the record-lookup family).

reading a UniProt accession out of text or a document (the extraction family).

checking whether a string is a well-formed RefSeq accession string (the refseq family).

checking whether a string is a well-formed Ensembl accession string (the ensembl family).

checking whether a string is a well-formed BioProject identifier string (the bioproject family).

checking whether a string is a well-formed SRA run identifier string (the sra family).

checking whether a string is a well-formed GEO series identifier string (the geo family).

checking whether a string is a well-formed BioSample identifier string (the biosample family).

checking whether a string is a well-formed astrophysics bibcode string (the ads family).

checking whether a string is a well-formed ASCL identifier string (the ascl family).

checking whether a string is a well-formed LSID string (the lsid family).

checking whether a string is a well-formed GenBank accession string (the genbank family).

checking whether a string is a well-formed digital object identifier string (the doi family).

checking whether a string is a well-formed handle-system string (the handle family).

checking whether a string is a well-formed uniform resource name (the urn family).

checking whether a string is a well-formed archival resource key (the ark family).

checking whether a string is a well-formed research activity identifier string (the raid family — a RAiD is issued as a DOI through DataCite and is format-identical to a DOI, so judging one says nothing about a UniProt accession).

checking whether a string is a well-formed preprint identifier string (the arxiv family).

checking whether a string is a well-formed bare decimal integer string (the pmid family).

checking whether a string is a well-formed PubMed Central ID string (the pmcid family).

checking whether a string is a well-formed researcher identifier string (the orcid family).

checking whether a serial number passes the ISSN check digit (the issn family).

checking whether a book number passes the ISBN-10 / ISBN-13 check digit (the isbn family).

checking whether a URL is well-formed (the url family).

checking whether a string is a well-formed ror string (the ror family).

checking whether a string is a well-formed virtual authority file identifier string (the viaf family).

checking whether a string is a well-formed wikidata identifier string (the wikidata family).

checking whether a string is a well-formed integrated authority file identifier string (the gnd family).

checking whether a string is a well-formed software-heritage string (the swh family).

checking whether a string is a well-formed openalex identifier string (the openalex family).

checking whether a string is a well-formed name identifier string (the isni family).

checking whether a library identifier string is well-formed (the isil family).

checking whether a string is a well-formed text-content string (the istc family).

checking whether a string is a well-formed science-resource string (the cstr family).

checking whether a string is a well-formed hal identifier string (the hal family).

checking whether a string is a well-formed research resource identifier string (the rrid family).

checking whether a barcode number string is well-formed (the ean family).

checking whether a barcode number string is well-formed (the gtin family).

checking whether a card number is well-formed (the credit-card family).

checking whether an email address is well-formed (the email family).

checking whether a phone number is well-formed (the phone family).

checking whether a universally unique identifier string is well-formed (the uuid family).

checking whether a string is a well-formed six-letter classification string (the cfi family).

checking whether a creditor-reference string is well-formed (the creditor-reference family).

reading a classification string out of a document (the classification-code-extraction family).

looking a string up by its classification code (the classification-code-lookup family).

assigning a new classification code to a string (the classification-code-assignment family).

The remaining neighbours use the standard wordings (each "checking whether a ... string is well-formed (the ... family)" or the matching action wording):

checking whether input is checked at all (the generic validation family).

checking whether a bank account number passes the IBAN check digit (the IBAN-validation family).

checking whether a version string is a well-formed semantic version (the semver-validation family).

checking whether a hardware address string is well-formed (the MAC-address-validation family).

checking whether a business identifier code string is well-formed (the BIC-validation family).

checking whether a cron-expression string is well-formed (the cron-expression-validation family).

turning a cron-expression string into a human-readable sentence (the cron-expression-description family).

checking whether anything runs on a schedule (the scheduled-execution family).

checking whether a date string is well-formed (the date-validation family).

checking whether a call times out (the timeout family).

checking whether a payment is processed (the payment-processing family).

reading a card number out of a document (the credit-card-extraction family).

checking whether a user is authenticated (the auth family).

hashing a password (the password-hashing family).

generating a password (the password-generation family).

encrypting a PDF (the PDF-encryption family).

sending an email (the email-sending family).

sending a text message (the SMS-sending family).

reading data out of a document (the document-extraction family).

scanning a barcode (the barcode-scanning family).

checking whether a password is strong (the password-strength family).

checking whether a document matches a JSON Schema (the JSON-Schema-validation family).

checking whether a domain name is well-formed (the domain-validation family).

checking whether an IP address is well-formed (the IP-validation family).

parsing JSON (the JSON-parsing family).

matching a regular expression (the regex family).

parsing a URL (the URL-parsing family).

fetching a URL (the URL-fetching family).

resolving a domain name (the DNS family).

generating a barcode (the barcode-generation family).

reading an account number out of a document (the account-extraction family).

reading a vehicle identification number out of a document (the VIN-extraction family).

decoding a vehicle identification number (the VIN-decoding family).

looking up a vehicle identification number's history (the VIN-history-lookup family).

checking whether a hex color string is well-formed (the hex-color-validation family).

checking whether a chemical registry number string is well-formed (the CASRN-validation family).

checking whether a stock-exchange identifier string is well-formed (the SEDOL-validation family).

checking whether a securities identifier string is well-formed (the ISIN-validation family).

looking up a securities identifier's record (the ISIN-record-query family).

reading a securities identifier out of a document (the ISIN-extraction family).

checking whether a security identifier string is well-formed (the CUSIP-validation family — a CUSIP is a 9-character security identifier with a mod-10 check digit, and judging one says nothing about a UniProt accession).

checking whether a device identifier string is well-formed (the IMEI-validation family).

checking whether a mobile equipment identifier string is well-formed (the MEID-validation family).

checking whether a legacy mobile equipment identifier string is well-formed (the ESN-validation family).

checking whether a music number string is well-formed (the ISMN-validation family).

checking whether an audiovisual number string is well-formed (the ISAN-validation family).

checking whether a release identifier string is well-formed (the GRid-validation family).

checking whether a serial number string is well-formed (the generic-serial-number family).

checking whether a financial instrument identifier string is well-formed (the FIGI-validation family).

looking up a financial instrument identifier's record (the FIGI-record-query family).

reading a financial instrument identifier out of a document (the FIGI-extraction family).

checking whether a recording code string is well-formed (the ISRC-validation family).

checking whether an Ethereum address string is well-formed (the Ethereum-address-validation family).

checking whether a Binance Smart Chain address string is well-formed (the Binance-Smart-Chain-address-validation family).

checking whether a Tron address string is well-formed (the Tron-address-validation family).

checking whether a Litecoin address string is well-formed (the Litecoin-address-validation family).

checking whether a Dogecoin address string is well-formed (the Dogecoin-address-validation family).

checking whether a bitcoin address string is well-formed (the bitcoin-address-validation family).

checking whether a transaction hash string is well-formed (the transaction-hash-validation family).

checking whether a private key string is well-formed (the private-key-validation family).

looking up a balance or transactions on a block explorer (the block-explorer family).

generating an address (the address-generation family).

reading an address out of a document (the address-extraction family).

confirming receipt of a payment (the payment-receipt family).

reading a spreadsheet (the spreadsheet-reading family).

generating a spreadsheet (the spreadsheet-generation family).

reading a Word document (the Word-reading family).

generating a Word document (the Word-generation family).

reading a presentation (the presentation-reading family).

generating a presentation (the presentation-generation family).

extracting text from a PDF (the PDF-extraction family).

generating a PDF (the PDF-generation family).

merging PDFs (the PDF-merging family).

splitting a PDF (the PDF-splitting family).

rotating a PDF (the PDF-rotation family).

filling a PDF form (the PDF-form-filling family).

watermarking a PDF (the PDF-watermarking family).

redacting a PDF (the PDF-redaction family).

compressing a PDF (the PDF-compression family).

annotating a PDF (the PDF-annotation family).

checking whether a container number string is well-formed (the container-number-validation family).

checking whether a ship number string is well-formed (the IMO-validation family).

checking whether a subscriber identity string is well-formed (the IMSI-validation family).

checking whether a tax identifier string is well-formed (the VATIN-validation family).

checking whether a structured creditor reference string is well-formed (the creditor-reference-validation family).

checking whether a classification string is well-formed (the classification-validation family).

checking whether a six-character classification string is well-formed (the CFI-validation family).
