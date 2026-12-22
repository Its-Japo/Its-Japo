import { useEffect, useRef, type ReactNode } from "react";
import { X } from "lucide-react";

interface DialogProps {
  open: boolean;
  onClose: () => void;
  label: string;
  children: ReactNode;
  onKeyDown?: (e: React.KeyboardEvent<HTMLDialogElement>) => void;
}

/** Native <dialog>: focus trapping, Escape-to-close and inert background for free. */
export function Dialog({ open, onClose, label, children, onKeyDown }: DialogProps) {
  const ref = useRef<HTMLDialogElement>(null);

  useEffect(() => {
    const el = ref.current;
    if (!el) return;
    if (open && !el.open) el.showModal();
    if (!open && el.open) el.close();
  }, [open]);

  return (
    <dialog
      ref={ref}
      aria-label={label}
      onClose={onClose}
      onKeyDown={onKeyDown}
      onClick={(e) => {
        // Clicking the backdrop (the dialog element itself) closes it
        if (e.target === e.currentTarget) onClose();
      }}
      className="m-auto w-[min(64rem,calc(100vw-2rem))] max-h-[calc(100svh-2rem)] overflow-y-auto rounded-2xl bg-ink p-0 text-bone shadow-[0_24px_80px_-20px_rgb(255_45_149/0.35)] backdrop:bg-void/85"
    >
      {open && (
        <div className="relative">
          <button
            type="button"
            onClick={onClose}
            aria-label="Close"
            className="absolute right-4 top-4 z-20 rounded-full bg-void/70 p-2 text-bone hover:text-magenta transition-colors"
          >
            <X size={22} />
          </button>
          {children}
        </div>
      )}
    </dialog>
  );
}
