# GovCloud Gotchas

Things that bite us in AWS GovCloud (us-gov-west-1 / us-gov-east-1) that
don't bite us in commercial partitions.

## ARN partition prefix

Commercial: `arn:aws:...`
GovCloud:   `arn:aws-us-gov:...`

Any policy, cross-account role, or resource reference that hardcodes
`arn:aws:` will silently fail to match in GovCloud. Always use the
partition data source:

```hcl
data "aws_partition" "current" {}

resource "aws_iam_policy" "example" {
  policy = jsonencode({
    Statement = [{
      Resource = "arn:${data.aws_partition.current.partition}:s3:::${var.bucket}/*"
    }]
  })
}
```

## Service endpoint availability

Not every AWS service is in GovCloud. Before you write the module,
check the [AWS GovCloud services page](https://aws.amazon.com/govcloud-us/details/). Recently burned by:

- Some Bedrock models not available in GovCloud
- A few Lambda runtimes lag commercial by 1-2 releases
- CloudFront edge locations differ

## FIPS endpoints

For IL4+ workloads, you must hit FIPS-compliant endpoints. The
provider picks these automatically with `use_fips_endpoint = true`:

```hcl
provider "aws" {
  region            = "us-gov-west-1"
  use_fips_endpoint = true
}
```

If you're seeing TLS/handshake errors in GovCloud that don't repro
in commercial, suspect FIPS first.

## Region naming in resource ARNs

GovCloud regions in ARNs: `us-gov-west-1`, `us-gov-east-1`.
NOT `us-gov-west-1a` (that's an AZ, not a region).
NOT `usgw1` (no shortcodes).

## IAM policy size limits

IAM managed policy size limit is the same (6144 chars), but GovCloud
accounts tend to accumulate compliance-required statements faster.
Hitting the limit? Split into multiple policies and attach both.

## KMS key policies

A KMS key in GovCloud cannot be shared to a commercial account, ever.
If you see a cross-partition sharing requirement in a ticket, escalate
before writing Terraform — the answer is "no."
