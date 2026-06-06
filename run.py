# run.py
import rebalancer as u

# --- YOUR SETTINGS ---
CONFIG_FILE       = 'config.ini'
ACCOUNT_NUMBER    = '451312674'
LOG_FILE          = 'screen'
VALIDATION_FOLDER = None
MAX_LOSS_TO_FORGO = 0
MAX_GAIN_TO_SELL  = 0
# ---------------------

conn    = u.EtradeConnection(CONFIG_FILE, LOG_FILE)
account = u.Account(ACCOUNT_NUMBER, conn, VALIDATION_FOLDER)

target_portfolio = u.TargetPortfolio()
target_portfolio.add_assetclass(
    target         = 100,
    name           = '1. US S&P 500',
    securities     = ['IVV', 'VOO', 'SPY'],
    badness_scores = [1, 2, 3]
)
target_portfolio.validate()

r = u.Rebalancer(account, conn, target_portfolio,
                 MAX_LOSS_TO_FORGO=MAX_LOSS_TO_FORGO,
                 MAX_GAIN_TO_SELL=MAX_GAIN_TO_SELL,
                 forced_buys={})

# Review the output above, then uncomment when ready to trade:
# r.rebalance()