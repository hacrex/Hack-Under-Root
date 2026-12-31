---
id: hur-2025-container-image-minimization
status: draft
category: Cloud & DevOps
archive_year: 2025
description: Reproduce a missing time zone in a minimal Go image, add the zone database and check the invoice date across midnight in India.
labels:
- Docker
- Go
- Container Images
---

# The Go binary starts in a scratch container. Why does the first invoice fail?

Your new container starts in a fraction of a second. The health check returns 200. The first invoice request fails with `unknown time zone Asia/Kolkata`.

If the old image worked, compare what the two images supplied **after the program started**. A Go executable can carry its own runtime and still look for time zone files when a customer asks for a local invoice date.

## Build a test that crosses midnight

Use a fresh directory with a file named `main.go`. This small example uses only the standard library. It turns one UTC instant into the local date a shop in India would print.

```go
package main

import (
    "fmt"
    "log"
    "time"
)

func main() {
    zone, err := time.LoadLocation("Asia/Kolkata")
    if err != nil {
        log.Fatal(err)
    }
    paid := time.Date(2025, 4, 30, 19, 0, 0, 0, time.UTC)
    fmt.Println(paid.In(zone).Format(time.RFC3339))
}
```

At 19:00 UTC on 30 April, the clock in India reads 00:30 on **1 May**. A fallback to UTC could produce a plausible invoice in the wrong accounting month. Failing loudly is useful here.

## Copy exactly one file into the final stage

Save this as `Dockerfile` alongside the program. It assumes a Linux container builder and uses the Go 1.24 series for the exercise.

```dockerfile
FROM golang:1.24 AS build
WORKDIR /src
COPY main.go .
RUN CGO_ENABLED=0 go build -trimpath -o /invoice main.go

FROM scratch
COPY --from=build /invoice /invoice
USER 65532:65532
ENTRYPOINT ["/invoice"]
```

Build and run the example with Docker.

```bash
docker build -t invoice-clock:bare .
docker run --rm invoice-clock:bare
```

The builder has a Go installation with zone data. The final stage contains just the executable. With no mounted database or embedded copy, the lookup should fail. Running the binary directly on your workstation can hide the problem because the operating system supplies the missing files.

Add `_ "time/tzdata"` to the import block. Rebuild as `invoice-clock:zones` and run that tag. Expect `2025-05-01T00:30:00+05:30`. The import makes a copy of the time zone database available inside the executable.

## Decide who owns updates

An embedded database travels with the binary. When time zone rules change, the build needs updated data and a fresh deployment. A supported runtime base with maintained zone files may suit a team that already rebuilds all its base images regularly.

Test the actual jobs the image must perform, including an HTTPS request if the service needs trusted certificates. Keep credentials out of the build context using `.dockerignore`, pin release inputs and scan the final image. The smallest useful image is the one that still prints the right date on the customer's invoice.

[Docker multi-stage builds](https://docs.docker.com/build/building/multi-stage/) · [Go time zone lookup](https://pkg.go.dev/time#LoadLocation) · [Embedded time zone data](https://pkg.go.dev/time/tzdata)
