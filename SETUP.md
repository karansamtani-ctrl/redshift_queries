# Redshift via GitHub Actions — setup

1. Copy these into your repo, keeping the folders:
   - `.github/workflows/redshift-query.yml`
   - `scripts/run_query.py`
   - `queries/connection_test.sql`

2. Add secrets: repo → **Settings → Secrets and variables → Actions → New repository secret**

   | Name | Value |
   |---|---|
   | `REDSHIFT_HOST` | `more-dw.cpeum8vakng6.ap-south-1.redshift.amazonaws.com` |
   | `REDSHIFT_PORT` | `5439` (Redshift default; your creds file says 1433, which is SQL Server's port) |
   | `REDSHIFT_DB` | `more` |
   | `REDSHIFT_USER` | your Redshift user (ideally a read-only one from IT) |
   | `REDSHIFT_PASSWORD` | the password — **after rotating it** |

3. Run it: **Actions → Redshift query → Run workflow** (default runs the connection test).
   The job log previews the first 20 rows; the full CSV is under **Artifacts** on the run page.

4. New query: add a `.sql` file under `queries/`, then run the workflow with its path.

## If the run times out connecting
The cluster is probably restricted to your office/VPN network. Ask IT to either allow
GitHub-hosted runner IPs on the Redshift security group, or set up a self-hosted runner
inside the network (then change `runs-on` to `self-hosted`).

## Never commit
`creds.py`, `creds.txt`, or any service-account JSON. Add them to `.gitignore`.
