import sys
from run_pipeline import run_pipeline

def main():
    if len(sys.argv) < 2:
        print("Usage:")
        print('  python app.py "Your question here"')
        sys.exit(1)

    question = sys.argv[1]
    run_pipeline(question)

if __name__ == "__main__":
    main()
