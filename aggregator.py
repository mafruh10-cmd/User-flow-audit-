SEVERITY_ORDER = {"critical": 0, "major": 1, "minor": 2}


def _sort_issues(issues: list[dict]) -> list[dict]:
    return sorted(issues, key=lambda x: SEVERITY_ORDER.get(x.get("severity", "minor"), 2))


def _count_severity(issues: list[dict]) -> dict:
    return {
        "critical": sum(1 for i in issues if i.get("severity") == "critical"),
        "major": sum(1 for i in issues if i.get("severity") == "major"),
        "minor": sum(1 for i in issues if i.get("severity") == "minor"),
    }


def _dedup(issues: list[dict], key_fields: list[str]) -> list[dict]:
    seen = set()
    result = []
    for issue in issues:
        fp = ":".join(str(issue.get(f, "")).lower()[:60] for f in key_fields)
        if fp not in seen:
            seen.add(fp)
            result.append(issue)
    return result


def aggregate(frame_results: list[dict]) -> dict:
    """
    Aggregate per-screen analysis into a structured report.
    """
    screens = []
    total_critical = total_major = total_minor = 0

    for frame in frame_results:
        hotspot_issues = _sort_issues(_dedup(frame.get("hotspot_issues", []), ["element", "issue"]))
        visual_issues = _sort_issues(_dedup(frame.get("visual_ux_issues", []), ["category", "issue"]))
        flow_issues = _sort_issues(_dedup(frame.get("flow_issues", []), ["issue"]))

        all_issues = hotspot_issues + visual_issues + flow_issues
        counts = _count_severity(all_issues)

        total_critical += counts["critical"]
        total_major += counts["major"]
        total_minor += counts["minor"]

        screens.append({
            "screen_name": frame.get("screen_name", "Unknown"),
            "screen_order": frame.get("screen_order", 0),
            "flow_position": frame.get("flow_position", ""),
            "destination_name": frame.get("destination_name"),
            "user_actions_available": frame.get("user_actions_available", []),
            "hotspot_count": len(frame.get("hotspots", [])),
            "hotspot_issues": hotspot_issues,
            "visual_ux_issues": visual_issues,
            "flow_issues": flow_issues,
            "issue_counts": counts,
            "total_issues": len(all_issues),
        })

    # Sort screens by flow order
    screens.sort(key=lambda s: s["screen_order"])

    return {
        "summary": {
            "total_screens": len(screens),
            "total_issues": total_critical + total_major + total_minor,
            "critical": total_critical,
            "major": total_major,
            "minor": total_minor,
        },
        "screens": screens,
    }
