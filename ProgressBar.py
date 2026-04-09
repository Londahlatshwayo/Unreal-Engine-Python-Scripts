import unreal
import time

def main():
    TotalSteps = 100
    DialogName = "Processing Task"
    with unreal.ScopedSlowTask(TotalSteps, DialogName) as slow_task:
        slow_task.make_dialog(can_cancel = True)

        for i in range(TotalSteps):
            if slow_task.should_cancel():
                break

            time.sleep(0.1)

            slow_task.enter_progress_frame(1)


if __name__ == "__main__":
    main()