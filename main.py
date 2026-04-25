from monitor.file_monitor import start_monitoring

def main():
    try:
        print("Starting Secure File Monitor...")
        start_monitoring()
    except Exception as e:
        print("ERROR OCCURRED:")
        print(type(e).__name__, "-", e)

if __name__ == "__main__":
    main()  